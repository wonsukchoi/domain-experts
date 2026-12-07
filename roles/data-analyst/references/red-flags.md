# Red Flags

### The newest period is down more than 10% against the prior period, and the query ran within two days of the period closing
- **Usually means:** the period is incomplete because events arrive late; second most likely, a real change that coincides with the timing.
- **First question:** what share of a prior period's final count was visible at the same point after close?
- **Data to pull:** the same query's output for the last 3 to 4 periods at the same lag, against their final counts.

### A metric steps up or down on a single day and stays at the new level
- **Usually means:** a tracking change, release or definition change; second most likely, a bot filter or a backfill.
- **First question:** what shipped, or was configured differently, on that date?
- **Data to pull:** release notes and tracking-plan changes for that date, plus the metric split by platform and app version.

### A total is higher after adding a join
- **Usually means:** the new table is one-to-many against the current grain and the sum is now fan-out inflated; second most likely, duplicate rows in the new table.
- **First question:** what does one row represent after the join?
- **Data to pull:** row count before and after the join, and the duplicate-key query on the new table.

### An average moves a lot with no visible change in the underlying behavior
- **Usually means:** a few extreme values are driving the mean; second most likely, a mix shift between segments of very different size.
- **First question:** what do the median and the 95th percentile show?
- **Data to pull:** the distribution (histogram or percentiles) and the top 20 rows by value.

### A subgroup shows a large effect and the overall result is flat
- **Usually means:** the subgroup was found by slicing after the fact, so it is likely noise; second most likely, a real heterogeneous effect worth testing.
- **First question:** how many slices were tried before this one, and was this one named in advance?
- **Data to pull:** the list of cuts run and the subgroup's sample size.

### Users who use a feature retain better, and someone proposes pushing the feature
- **Usually means:** selection, since engaged users find more features; second most likely, a real effect mixed with selection.
- **First question:** how do users compare at the same tenure and the same early activity level, with and without the feature?
- **Data to pull:** retention by cohort age, stratified by first-week activity.

### A field has a single value for more than 50% of rows
- **Usually means:** a default fill for missing data; second most likely, a field that is only populated for one product path. The 50% line is a stated heuristic.
- **First question:** which code path populates this field, and what does it write when it has nothing?
- **Data to pull:** value counts by source, platform and date.

### Two reports of the same metric differ by more than 5%
- **Usually means:** different filters, windows or populations; second most likely, a join problem on one side.
- **First question:** are the two definitions identical, field for field?
- **Data to pull:** both queries, side by side, and the count under each filter.

### The analysis needs a different answer than the data gives, and the requester keeps asking for another cut
- **Usually means:** the conclusion was chosen before the question was asked; second most likely, the decision is not really data-driven.
- **First question:** what result would change your mind?
- **Data to pull:** the original decision statement from step 1 of the decision framework.
