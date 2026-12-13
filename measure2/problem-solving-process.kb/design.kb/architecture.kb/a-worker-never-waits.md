---
label: WORKER_NEVER_WAITS
standing: agent
why:
  - ../requirements.kb/no-standing-workers.md
  - ../requirements.kb/bounded-work.md
---

# A worker that poses sub-questions exits

It does not wait for them. Composing their results into its answer is
a later, fresh run, started when each has an answer that holds.
