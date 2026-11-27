---
label: RESOURCE_HOME
standing: open
---

# Where does a long-lived resource, such as a GPU device, live?

The spec has no term for a resource: something acquired once, held across
many messages, and released at the end, such as a WebGPU device or an
IndexedDB connection. The model cannot hold one, because the model is
plain data, and commands and subscriptions are descriptions. Acceptance
program 2 (the GPU) needs a home for one, and the spec's F9 promises
that `stop` leaves nothing running.

| | [subscription owns][sub-c] | [factory][fac-c] | [ids in model][ids-c] | [render holds][rend-c] |
|---|---|---|---|---|
| Who holds the device | a source, for as long as its subscription is listed | a closure in a per-run factory | a registry outside the core, named by ids in the model | the `render` callback, lazily |
| Destroyed on `stop` by | the core, through the source's stop function | the application, calling `dispose()` itself | the application | nobody |
| Loss and re-acquisition | more replies of the same source | a second subscription and a new command | the same, plus stale ids | invisible to the program |
| Needs from the core | nothing new | a stop hook | a stop hook | a stop hook |
| Coded in the spike | yes | yes | no | no |

Evidence: [the leak][leak], [what a source can do][owned], [prior
art][prior]. Which candidate is chosen is independent of
[where drawing happens][draw]: each candidate has a natural pairing, but
a factory could emit draw commands and a source could draw in `render`.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [subscription owns][sub-c]. It is the only candidate that is coded,
> leak-free under `stop`, and needs nothing new from the core. Its
> two open points, the IndexedDB connection source and device retry,
> are argued and untested.

## Ruling

[sub-c]: resource-home.kb/subscription-owns.md
[fac-c]: resource-home.kb/factory.md
[ids-c]: resource-home.kb/ids-in-model.md
[rend-c]: resource-home.kb/render-holds.md
[leak]: ../findings.kb/factory-resource-leak.md
[owned]: ../findings.kb/subscription-owned-resource.md
[prior]: ../findings.kb/prior-art-resource-homes.md
[draw]: draw-placement.md
