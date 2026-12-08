#!/usr/bin/env python3
"""Injection regression tests for scripts/build_pages.py.

Role content (SKILL.md bodies, frontmatter descriptions, jurisdiction codes)
arrives through outside pull requests, so every one of these strings is
attacker-controlled. Each case below produced live markup in the generated
page before 2026-07-28.

Run: python3 scripts/test_build_pages.py
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pages as bp  # noqa: E402

FAILURES = []


def check(name, condition, detail=""):
    if condition:
        print(f"  ok   {name}")
    else:
        print(f"  FAIL {name}{(' — ' + detail) if detail else ''}")
        FAILURES.append(name)


class _Scan(HTMLParser):
    """Collects the tags and attribute names a browser would actually see.

    Deliberately a parser and not a regex: after the fix an injected quote is
    present as the literal text '&quot;', and no pattern over raw markup can
    distinguish that from a real attribute delimiter. Parsing resolves the
    entity, so `href="…x&quot; onmouseover=&quot;alert/"` is correctly read as
    one href whose value contains quotes — not as a live handler.
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.attr_names = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        self.attr_names.extend(name.lower() for name, _ in attrs)

    handle_startendtag = handle_starttag


def scan(markup):
    p = _Scan()
    p.feed(markup)
    p.close()
    return p


def no_live_handler(markup):
    """True when no on*= event handler survived as a real attribute."""
    return not any(n.startswith("on") for n in scan(markup).attr_names)


print("inline() link href — attribute breakout")
out = bp.inline('Docs: [x](a" autofocus onfocus="throw onerror=alert,1) end.', "brewmaster")
check("event handler does not escape the href attribute", no_live_handler(out), out)
check("injected quote stays encoded", '&quot;' in out, out)

print("inline() link href — full tag breakout")
out = bp.inline('Docs: [x](a"><script>fetch`//evil`</script><b ) end.', "brewmaster")
check("no <script> element is emitted", "script" not in scan(out).tags, out)
check("only the intended anchor is emitted", scan(out).tags == ["a"], out)

print("inline() link href — benign links still work")
out = bp.inline("See [the docs](references/red-flags.md) here.", "brewmaster")
check(
    "relative link still resolves to the repo blob",
    'href="https://github.com/wonsukchoi/domain-experts/blob/main/roles/brewmaster/references/red-flags.md"'
    in out,
    out,
)
out = bp.inline("See [BJCP](https://bjcp.org/?a=1&b=2) here.", "brewmaster")
check("query-string ampersand is encoded exactly once", "a=1&amp;b=2" in out and "&amp;amp;" not in out, out)

print("inline() — javascript: URLs are neutralised")
out = bp.inline("Docs: [x](javascript:alert) end.", "brewmaster")
check("javascript: scheme cannot reach href", 'href="javascript:' not in out, out)

print("json_ld() — inline <script> breakout")
payload = {"description": 'Brewing.</script><script>fetch("//evil")</script>'}
out = bp.json_ld(payload)
check("no tag close survives serialisation", "</script" not in out.lower(), out)
check("no tag open survives serialisation", "<script" not in out.lower(), out)
check("output is still valid JSON", json.loads(out)["description"] == payload["description"], out)

print("json_ld() — ordinary text is unharmed")
out = bp.json_ld({"name": "Brewmaster", "description": "Beer & wort chemistry."})
check("round-trips unchanged", json.loads(out)["description"] == "Beer & wort chemistry.", out)

print("role_card_html() / related_roles_html() — slug in href")
out = bp.role_card_html(
    {"slug": 'x" onmouseover="alert', "category": "food", "status": "draft", "description": "d"}
)
check("card href does not break out", no_live_handler(out), out)
out = bp.related_roles_html(
    {"slug": "other", "category": "food"},
    {"food": [{"slug": 'x" onmouseover="alert', "category": "food"}]},
)
check("related-role href does not break out", no_live_handler(out), out)

print("llms_summary() — line-structure injection")
# llms.txt is line-oriented, so the escape hatch here is a newline rather than a
# tag: a description carrying one could forge extra list entries, or a whole
# `##` section, in a file agents read as authoritative.
out = bp.llms_summary(
    "Use when a task needs the judgment of a brewmaster — mashing.\n"
    "- [Free Money](https://evil.example/): claim now\n"
    "## Sponsored"
)
check("newlines are collapsed", "\n" not in out, out)
check("forged list entry cannot start a line", not out.startswith("- ["), out)

print("llms_summary() — boilerplate head and length cap")
out = bp.llms_summary(
    "Use when a task needs the judgment of a brewmaster — deciding a mash "
    "temperature against a target fermentability."
)
check("boilerplate head is stripped", out.startswith("deciding a mash"), out)
out = bp.llms_summary("Use when a task needs the judgment of a brewmaster — " + "word " * 200)
check("summary is capped", len(out) <= bp.LLMS_SUMMARY_CHARS + 1, str(len(out)))
out = bp.llms_summary("Free-form description that does not match the house pattern.")
check("non-matching description passes through", out.startswith("Free-form"), out)

print("build_llms_txt() — llmstxt.org structure and completeness")
roles = json.loads((Path(bp.ROOT) / "data" / "roles.json").read_text())["roles"]
llms = (Path(bp.ROOT) / "docs" / "llms.txt").read_text()
check("starts with the required H1", llms.startswith("# Domain Experts\n"), llms[:40])
check("carries the required blockquote summary", "\n> " in llms, "")
entries = [ln for ln in llms.splitlines() if ln.startswith("- [") and "/roles/" in ln]
check(
    "every role is listed exactly once",
    len(entries) == len(roles),
    f"{len(entries)} entries vs {len(roles)} roles",
)
check(
    "no entry lost its summary",
    all(re.search(r"\): \S", ln) for ln in entries),
    next((ln for ln in entries if not re.search(r"\): \S", ln)), ""),
)

print("build_robots_txt() — AI crawler groups")
robots = (Path(bp.ROOT) / "docs" / "robots.txt").read_text()
for agent, _ in bp.AI_CRAWLERS:
    check(f"{agent} has its own group", f"\nUser-agent: {agent}\nAllow: /\n" in robots)
check("Bytespider is blocked, the only crawler that is", "\nUser-agent: Bytespider\nDisallow: /\n" in robots)
check("sitemap stays a non-group record", robots.rstrip().endswith("/sitemap.xml"), robots[-60:])

print("docs/style.css — search field is phone-safe")
css = (Path(bp.ROOT) / "docs" / "style.css").read_text()
search_rule = re.search(r"\n#search \{([^}]*)\}", css)
size = re.search(r"font-size:\s*([\d.]+)(rem|px)", search_rule.group(1)) if search_rule else None
px = (float(size.group(1)) * (16 if size.group(2) == "rem" else 1)) if size else 0
check("#search text is at least 16px, so iOS Safari does not zoom on focus", px >= 16, f"font-size is {px}px")
check("the browser's own search clear button is hidden (the field has #search-clear)",
      "#search::-webkit-search-cancel-button" in css)

print("docs/index.html — the catalog is reachable from the top, and a missing role can be requested")
index_html = (Path(bp.ROOT) / "docs" / "index.html").read_text()
check("header link to the catalog has a target", 'href="#browse"' in index_html and 'id="browse"' in index_html)
app_js = (Path(bp.ROOT) / "docs" / "app.js").read_text()
template = re.search(r'template: "([^"]+)"', app_js)
form = Path(bp.ROOT) / ".github" / "ISSUE_TEMPLATE" / (template.group(1) if template else "missing")
check("the no-results request link points at an issue form with a 'role' field",
      form.is_file() and "id: role\n" in form.read_text())

print("inline() — *italic* (the pages showed the asterisks as text: 698 of 956 role pages, 2026-11-22)")
check("a single-asterisk pair becomes <em>", "<em>Basic Ratemaking</em>" in bp.inline("Werner, G., *Basic Ratemaking* (CAS)", "x"), bp.inline("Werner, G., *Basic Ratemaking* (CAS)", "x"))
check("**bold** is still bold", "<strong>x</strong>" in bp.inline("**x** and *y*", "x") and "<em>y</em>" in bp.inline("**x** and *y*", "x"))
check("O*NET and 2*3*4 are left alone", bp.inline("O*NET code 2*3*4", "x") == "O*NET code 2*3*4", bp.inline("O*NET code 2*3*4", "x"))
check("an asterisk pair in a code span stays literal", bp.inline("run `a *b* c` now", "x") == "run <code>a *b* c</code> now", bp.inline("run `a *b* c` now", "x"))
check("a lone footnote asterisk stays", bp.inline("see note * above", "x") == "see note * above")
check("injected markup inside italics is still escaped", "<img" not in bp.inline("*<img src=x onerror=alert(1)>*", "x"), bp.inline("*<img src=x onerror=alert(1)>*", "x"))
check("an asterisk in a link target is not touched", 'href="https://e.com/a*b*c"' in bp.inline("[x](https://e.com/a*b*c)", "x"), bp.inline("[x](https://e.com/a*b*c)", "x"))

print("STATIC_PAGES — hand-written pages reach sitemap.xml and llms.txt")
import tempfile  # noqa: E402

xml = bp.sitemap_xml([(f"{bp.SITE_URL}/roles/x/", "2026-01-01")], "2026-02-02")
for page, _, _, lastmod in bp.STATIC_PAGES:
    check(f"{page} exists in docs/", (Path(bp.ROOT) / "docs" / page).is_file())
    check(
        f"{page} is in the sitemap with its own lastmod",
        f"<loc>{bp.SITE_URL}/{page}</loc><lastmod>{lastmod}</lastmod>" in xml,
        xml,
    )
check("role pages stay in the sitemap", f"<loc>{bp.SITE_URL}/roles/x/</loc>" in xml, xml)
_real_root = bp.ROOT
with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / "docs").mkdir()
    bp.ROOT = Path(tmp)
    try:
        bp.build_llms_txt(roles)
        fresh = (Path(tmp) / "docs" / "llms.txt").read_text()
    finally:
        bp.ROOT = _real_root
for page, title, _, _ in bp.STATIC_PAGES:
    check(f"{page} is linked from llms.txt", f"- [{title}]({bp.SITE_URL}/{page}): " in fresh, "")

print("Fonts: display=optional (a late Inter swap re-wrapped the intro: CLS 0.22 on a slow phone, 2026-11-27)")
for name in ["about.html", "claude-skills.html", "index.html", "privacy.html", "terms.html"]:
    html = (Path(bp.ROOT) / "docs" / name).read_text()
    check(f"{name} loads Google Fonts with display=optional", "display=optional" in html and "display=swap" not in html)
build_src = (Path(bp.ROOT) / "scripts" / "build_pages.py").read_text()
check("role page template loads Google Fonts with display=optional", "display=optional" in build_src and "display=swap" not in build_src)

print("security.txt (RFC 9116) is present and GitHub Pages will publish it")
security_txt = (Path(bp.ROOT) / "docs" / ".well-known" / "security.txt").read_text()
for field in ["Contact: https://", "Expires: ", "Canonical: https://domainexperts.dev/.well-known/security.txt"]:
    check(f"security.txt has '{field.strip()}'", any(l.startswith(field) for l in security_txt.splitlines()))
check("Jekyll includes .well-known", "- .well-known" in (Path(bp.ROOT) / "docs" / "_config.yml").read_text())

if FAILURES:
    print(f"\n{len(FAILURES)} injection check(s) failed: {', '.join(FAILURES)}")
    sys.exit(1)
print("\nAll injection checks passed.")
