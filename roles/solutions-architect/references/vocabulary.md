# Vocabulary

### Availability
Share of time a workload performs its agreed function when required.
**In use:** "We measure availability on successful requests, planned maintenance included."
**Common misuse:** Reporting server uptime while users get errors.

### Durability
Whether stored data survives over time without loss.
**In use:** "The store is durable, but the service in front of it was down all morning."
**Common misuse:** Using it as a synonym for availability.

### RTO (recovery time objective)
Maximum acceptable delay between interruption and restoration of service.
**In use:** "RTO is four hours, so a six-hour restore fails it."
**Common misuse:** Quoting the best drill time as the objective.

### RPO (recovery point objective)
Maximum acceptable time since the last data recovery point, which bounds how much data can be lost.
**In use:** "Nightly backups cannot meet a 15-minute RPO."
**Common misuse:** Reading it as how long recovery takes.

### Disaster recovery
Restoring a separate copy of the whole workload after a major event; high availability deals with component failures.
**In use:** "Multiple zones cover availability; the region plan is the DR question."
**Common misuse:** Calling a redundant instance a DR plan.

### Pilot light
Data replicated and core infrastructure provisioned, with application servers off; it cannot serve requests until action is taken.
**In use:** "Pilot light is fine if switching on fits inside the RTO."
**Common misuse:** Using it interchangeably with warm standby.

### Warm standby
A scaled-down but working copy that can take traffic at reduced capacity at once.
**In use:** "Warm standby only needs scaling up, not turning on."
**Common misuse:** Assuming it already carries full production load.

### Rehost / replatform / refactor
Move unchanged; move with some optimization; change the architecture to use cloud features.
**In use:** "Replatform the database, rehost the rest, refactor nothing before the deadline."
**Common misuse:** Calling a lift and shift "cloud-native".

### Hard / soft dependency
Failure of a hard dependency interrupts the caller; failure of a soft one is compensated for.
**In use:** "Recommendations are soft: show a static list."
**Common misuse:** Calling a call soft because it is asynchronous while the user still waits on its result.

### Shared responsibility
The provider secures the infrastructure of the cloud; the customer secures what they put in it, with the split depending on the service.
**In use:** "On virtual machines, guest patching is ours."
**Common misuse:** "The provider is certified, so we are compliant."
