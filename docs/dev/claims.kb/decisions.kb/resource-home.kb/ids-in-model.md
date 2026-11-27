---
label: RESOURCE_HOME_IDS_IN_MODEL
standing: open
why:
  - ../../findings.kb/factory-resource-leak.md
---

# The model holds an id; a registry outside the core holds the resource

Commands acquire, draw on and destroy resources through ids minted at
run time. The model stores the id and a status. The registry that maps
ids to devices lives with the application.

The spike did not code this. By its reading it is the
subscription-owns design with run-time ids where that design uses names
known at `init`, and with the factory's lifecycle gap: the same stop
hook is needed ([finding][leak]). It adds stale ids: a reply or draw may
name a resource that has since been replaced.

What it keeps: resources are entirely data-addressed, and the core
needs no notion of ownership.

What it costs: everything the factory costs, plus stale-id handling.

What it would change in `SPEC.md` if chosen: the same stop hook as the
factory, and a statement of how ids are minted and invalidated.

[leak]: ../../findings.kb/factory-resource-leak.md
