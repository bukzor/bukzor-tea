---
label: WORKER_SPLIT_GUARANTEE
standing: open
---

# Does the spec promise that `update` can run apart from the interpreters?

This is the spec's F7, which says the core "needs only the language and
`queueMicrotask`, so it runs unchanged in a worker or in Node". That is
a claim about the environment. The plan used it as if it also meant that
`update` may run in one realm (a worker) and the handlers and sources in
another, with commands crossing between them. The spike shows the split
works under both reply-routing designs, so the split excludes neither.
The question is whether the spec should promise it.

| | [environment claim][env-c] | [explicit split][split-c] |
|---|---|---|
| F7 says | the whole runtime can live in a worker | and interpreters may run in another realm |
| Promises | nothing about a boundary | only leaf payloads, replies and views cross |
| Constrains the core | no | yes: handlers keep seeing data, not routes |

Evidence: [what crosses][boundary], [what the adapter needs][api],
[latency][lat].

No front-runner: the spike showed the split needs nothing from the core,
and that fact argues for neither wording. The evidence that would
produce one is a requirement that says who splits, for example a browser
Web Worker program in the acceptance tests.

## Ruling

[env-c]: worker-split-guarantee.kb/environment-claim.md
[split-c]: worker-split-guarantee.kb/explicit-split.md
[boundary]: ../findings.kb/worker-split-boundary.md
[api]: ../findings.kb/split-adapter-public-api.md
[lat]: ../findings.kb/worker-view-latency.md
