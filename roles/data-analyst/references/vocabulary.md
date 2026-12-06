# Vocabulary

### Grain
What one row in a table represents (one event, one order line, one account-day). Joins and sums are only safe when the grain is known at each step.
**In use:** "That table is at order-line grain, so summing order amount after the shipment join double counts."
**Common misuse:** treating grain as the same as "granularity of the chart", or never asking what a row is.

### Cohort
A group of users defined by a shared starting event and date, tracked over time since that start.
**In use:** "Compare the October signup cohort to the September one at week 4, not at today's date."
**Common misuse:** comparing a young group's current number to an old group's current number.

### Confounder
A third variable that influences both the supposed cause and the outcome, producing an association with no causal link.
**In use:** "Tenure is a confounder here: older accounts both use the feature and retain better."
**Common misuse:** using it as a synonym for "noise" or "outlier".

### Selection bias
A distortion because the observed group is not a random sample of the group of interest.
**In use:** "We only survey people who finish onboarding, so the satisfaction score has selection bias."
**Common misuse:** calling any small sample "biased"; small and biased are different problems.

### Late-arriving data
Events that land in the warehouse after the period they belong to has closed.
**In use:** "Mobile events arrive late, so the newest day is always understated."
**Common misuse:** reading the understated latest period as a decline.

### Effect size
The magnitude of a difference, in the metric's own units or standardized units, independent of whether it is statistically detectable.
**In use:** "It is significant, but the effect size is 0.1 percentage points, below what we would act on."
**Common misuse:** treating a small p-value as a large effect.

### Confidence interval
A range computed so that, over repeated samples, a stated share of such ranges would contain the true value.
**In use:** "The 95% interval for the lift runs from -0.3 to 1.9 points, so we cannot rule out zero."
**Common misuse:** reading it as "95% chance the true value is inside this specific range".

### Median
The middle value when the data is sorted; half the observations fall below it.
**In use:** "Report median order value; a few enterprise orders pull the mean up."
**Common misuse:** assuming mean and median tell the same story for skewed data.

### Funnel
An ordered sequence of steps a user passes through, with the share who reach each step.
**In use:** "Checkout drops at the payment step, from 62% to 41% of users who reached shipping."
**Common misuse:** computing step rates against different denominators, so the steps do not chain.

### Survivorship bias
Drawing conclusions from the units that remain after a filter that removed the rest.
**In use:** "Average tenure of current customers is high because the customers who left are not in the table."
**Common misuse:** reserving the term for stock-picking and missing it in routine customer tables.

### Backfill
Re-running a pipeline to fill in or correct historical data.
**In use:** "The step change on the 14th is the backfill, not a behavior change."
**Common misuse:** assuming a backfill leaves reported historical numbers unchanged.

### Seasonality
A regular pattern tied to the calendar (day of week, month, holiday) that repeats independent of any change you made.
**In use:** "Compare to the same week last year, not to last week, because of the holiday."
**Common misuse:** comparing a holiday week to a normal week and attributing the gap to a release.
