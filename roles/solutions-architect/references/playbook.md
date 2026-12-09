# Playbook

Figures in the filled examples are illustrative inputs. Replace them with measured or quoted values.

## 1. Intake sheet (filled)

| Field | Entry |
|---|---|
| Outcome | Warehouse staff see stock changes from stores within 60 s |
| Money or obligation at risk | Oversold orders: 140 a month at $22 handling each = $3,080 a month |
| Deadline and why | 2027-03-01, before the seasonal peak |
| Who accepts trade-offs | Head of fulfilment |
| Fixed constraints | Existing ERP stays; customer data stays in-country |
| Peak load | 35 stock events per second, 3× average |
| Out of scope | Replacing the point-of-sale system |

## 2. Quality scenarios

| Quality | Event | Required response | Proof |
|---|---|---|---|
| Performance | 35 events/s for 1 hour | 95% visible within 60 s | Load test at 2× peak |
| Reliability | ERP down for 2 hours | Stores keep selling; events replay with none lost | Disconnect drill |
| Security | A store device is stolen | Its access revoked within 15 min | Timed revocation |
| Modifiability | A second sales channel is added | No change to the ERP adapter | Design review |

## 3. Availability worksheet

1. List every component a successful request must touch.
2. Mark each hard or soft (see vocabulary).
3. Take each hard component's design goal. Where none is published, estimate MTBF / (MTBF + MTTR): 150 days between failures and 1 hour to recover gives about 99.97%.
4. Multiply the availabilities of the hard ones. This assumes they fail independently; a shared cause makes the result wrong.
5. For independent redundant copies use 100% minus the product of failure rates: two at 99.9% give 99.9999%.
6. Compare with the target and write the gap in hours per year before proposing a change.

## 4. Migration triage (filled)

| Application | Evidence | Strategy | Reason |
|---|---|---|---|
| Old reporting server | No inbound connection for 90 days | Retire | Confirm with the owner, archive data first |
| Document system | Licensed product, 400 users, vendor now sells it as SaaS | Repurchase | Removes server upkeep |
| Order database | Self-managed, patching behind | Replatform | Move to a managed database |
| 40 line-of-business VMs | No change planned in 12 months | Rehost | Nothing to gain from changing them during the move |
| Plant controller app | Depends on special hardware | Retain | No cloud equivalent |
| Pricing monolith | Data center lease ends 2027-06-30; refactor estimated at 11 months from 2026-12 | Rehost now | A refactor would finish about 4 months after the lease |

AWS screening marks: average CPU and memory under 5% is a "zombie" application; 5 to 20% over 90 days is "idle". AWS lists these as reasons to retire and also as cases to retain in the source environment, so ask the owner. The seventh strategy, relocate, moves a platform to its cloud version without rewriting the application.

## 5. Strangler cutover

1. Put a routing layer in front of the legacy system with no behavior change.
2. Pick the first slice: one capability users notice, where under 10% of requests write (stated heuristic).
3. Build it beside the legacy system; compare outputs on real reads.
4. Shift traffic 1%, 10%, 50%, 100%, holding at each step for a full business cycle (stated heuristic).
5. Keep the route back until the old code path is deleted.

## 6. Pre-go-live review

Run as a conversation with the build team, one question per pillar:

| Pillar | Question | Blocks go-live if |
|---|---|---|
| Operational excellence | Who is paged, and with what runbook? | No named rotation |
| Security | Which controls are ours under shared responsibility? | Guest patching or data encryption unowned |
| Reliability | When was restore last run? | Never |
| Performance efficiency | What load was tested? | Below expected peak |
| Cost optimization | What is the monthly forecast and who sees the bill? | No owner |
| Sustainability | What idles outside business hours? | Does not block; log it |

The "blocks" column is a stated heuristic. Write each blocker as a risk with an owner and date.
