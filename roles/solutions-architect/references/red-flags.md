# Red flags

Thresholds without a source are stated heuristics.

### Availability target stated, no downtime cost per hour
- **Usually means:** The number was copied from a contract template or a vendor page; second, nobody owns the budget.
- **First question:** "What happens, in money or obligation, during one hour down at the worst time?"
- **Data to pull:** Revenue or transaction volume by hour, contract penalty clauses.

### Target of 99.99% over a path with a hard dependency at 99.9% or lower
- **Usually means:** Availabilities were not multiplied; second, an external service was left off the diagram.
- **First question:** "Does the request still succeed when that service is down?"
- **Data to pull:** Dependency list per critical path, provider availability terms, last 12 months of incidents.

### RTO and RPO identical across every workload
- **Usually means:** Objectives were chosen once and pasted; second, no business impact analysis.
- **First question:** "Which of these would you restore first?"
- **Data to pull:** Workload tier list with an owner per tier.

### No restore or failover drill in the past 12 months
- **Usually means:** Recovery is a diagram; second, the team fears the drill will fail.
- **First question:** "How long did the last restore take, start to serving traffic?"
- **Data to pull:** Drill records, backup job logs, recovery runbook.

### Replication listed as the only data protection
- **Usually means:** Availability and recovery from corruption were treated as one problem.
- **First question:** "If a bad job deletes rows at 10:00, what do we restore from at 11:00?"
- **Data to pull:** Point-in-time recovery settings and retention.

### Failover depends on creating or resizing resources during the incident
- **Usually means:** Cost trimmed from the standby; second, quotas in the recovery region never checked.
- **First question:** "What if the provisioning API or quota is unavailable that day?"
- **Data to pull:** Recovery region quotas, failover script, capacity already running there.

### Migration plan with refactoring in most of the portfolio
- **Usually means:** Modernization goals folded into a deadline-driven move.
- **First question:** "Which of these cannot meet its need if moved as it is?"
- **Data to pull:** Portfolio list with strategy, owner and utilization.

### Rewrite with no production release planned for more than 6 months
- **Usually means:** Big-bang replacement; second, the legacy behavior is not understood.
- **First question:** "What is the smallest capability we could move next month?"
- **Data to pull:** Release plan, legacy feature usage logs.

### Decision records missing for choices that are expensive to reverse
- **Usually means:** Decisions made in meetings; second, the architect is the only memory.
- **First question:** "What did we reject, and what would change our mind?"
- **Data to pull:** ADR folder, compared with database, region, identity and integration choices.

### Monthly run cost more than 20% over the design estimate
- **Usually means:** Data transfer or idle environments left out; second, load differs from the assumption.
- **First question:** "Which line was not in the estimate?"
- **Data to pull:** Bill by service and tag against the estimate sheet.
