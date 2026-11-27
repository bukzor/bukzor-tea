---
label: WORKER_SPLIT_ENVIRONMENT
standing: open
why:
  - ../../findings.kb/worker-split-boundary.md
---

# F7 stays a claim about the environment

F7 says the core runs unchanged in a worker or in Node, and no more.
Arguments about reply routing (D1) stop citing a worker split. Whoever
writes a split adapter builds it on the public handler and source types.

What it keeps: no promise beyond what the spike's runs support.

What it costs: nothing is promised to a split adapter's author, though
[the spike][api] found the public API enough.

What it would change in `SPEC.md` if chosen: nothing in F7. The plan's
hypothesis 1 loses its F7 leg either way ([finding][boundary]).

[boundary]: ../../findings.kb/worker-split-boundary.md
[api]: ../../findings.kb/split-adapter-public-api.md
