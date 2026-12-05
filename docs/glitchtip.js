// Browser error reporting to the self-hosted GlitchTip (project "domainexperts"). The Sentry SDK is
// loaded from the pinned, SRI-checked CDN bundle just before this file (both deferred, in order).
// Errors only: no tracing, no replay. The DSN is a public client key.
if (window.Sentry) {
  Sentry.init({
    dsn: "https://cb4183b0d27e4d24b5047f56252dc5e4@errors.wonsukchoi.com/8",
    environment: "production",
    tracesSampleRate: 0,
  });
}
