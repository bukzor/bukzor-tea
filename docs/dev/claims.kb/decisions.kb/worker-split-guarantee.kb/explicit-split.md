---
label: WORKER_SPLIT_EXPLICIT
standing: open
why:
  - ../../findings.kb/worker-split-boundary.md
  - ../../findings.kb/worker-view-latency.md
  - ../../findings.kb/split-adapter-public-api.md
---

# F7 states the split

F7 adds: interpreters may run in another realm than `update`; only leaf
command and subscription payloads, replies and views cross. This wording
is honest for both reply-routing designs ([finding][boundary]).

What it keeps: a promise a user can build on, tested in Node.

What it costs: the core must keep the boundary between a command's data
and its reply route, for every future design. The promise is tested only
with `worker_threads`, not a browser Web Worker, and the extra frame of
latency from posting views is a cost the user inherits
([measured][lat]).

What it would change in `SPEC.md` if chosen: F7 gains the sentence above.

[boundary]: ../../findings.kb/worker-split-boundary.md
[lat]: ../../findings.kb/worker-view-latency.md
