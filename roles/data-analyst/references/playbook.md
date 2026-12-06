# Playbook

## Metric definition (fill before running any query)

| Field | Example |
|---|---|
| Metric name | Weekly signups |
| Event | `signup_completed` fired after email confirmation |
| Population | All new accounts, excluding internal test domains |
| Time window | Monday 00:00 to Sunday 23:59, account timezone UTC |
| Unit | Count of distinct `account_id` |
| Source table and grain | `events.signup_completed`, one row per event |
| Known lag | Mobile events can arrive late; measure completeness before using the newest period |
| Requester sign-off | Name and date |

## Pre-analysis data profile

Run each step and paste the result into the analysis notes.

1. Row count per day for the full window. A day at half the neighbors' level is a pipeline gap until proven otherwise.
2. Null rate for every field used in a filter or join.
3. Duplicate check on the intended key: `SELECT key, COUNT(*) FROM t GROUP BY key HAVING COUNT(*) > 1`.
4. Min and max of each date and numeric field. A date in 1970 or a negative amount is a default value, not a fact.
5. Latest record timestamp versus now.

## Reconciliation checklist (stop at the first failure)

1. Does the total match one independent figure (finance report, billing export)? If the gap is over 1%, find it before continuing. The 1% figure is a stated working threshold, not a standard.
2. Does the row count after each join equal the row count before it at the intended grain?
3. Do 10 randomly chosen rows match the source system when checked by hand?
4. Does the period you report cover only complete data?

## Fallback positions when the data cannot answer

In order of preference:

1. Give the best-supported answer with its interval and the assumption it rests on.
2. Propose a cheap extra cut of existing data that would narrow it, with the time it takes.
3. Propose a test or instrumentation change, with the sample size or duration needed.
4. Say plainly that the question cannot be answered with current data.

## Stakeholder write-up template

```
Answer: <one sentence, in the requester's units>
Decision this supports: <the decision named in step 1>
Evidence: <one chart or one table>
How sure: <sample size, interval, or the confounder not removed>
What would change this: <the one check that could reverse the answer>
Query: <link to the saved query>
```
