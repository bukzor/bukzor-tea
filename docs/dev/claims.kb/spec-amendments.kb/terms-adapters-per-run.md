---
label: TERMS_ADAPTERS_PER_RUN
standing: agent
why:
  - ../findings.kb/subscription-owned-resource.md
---

# The spec implies that an adapter is created per run, but does not say so

The Terms entry for Adapter should say that its handlers and sources may
come from a per-run factory call, and that the core keeps no state
between instances.

> [!DRAFT] agent-authored 2026-11-27, vetoable

Terms now reads:

> Adapter: A separate package that provides handlers, sources, or a view
> binding.

F9 says "Multiple instances can coexist, with no globals", and F10 says
handlers and sources "combine into one set that is passed to `run`".
Together they imply an adapter's set is built for a run, which an adapter
holding a device has to do: both GPU designs in the spike built their
handler set from a per-run owner object that shared a name-to-device map
between source and handler ([finding][f]). The spec never says it, so a
reader may take a handler set for a module-level constant.

Proposed text for the Adapter row:

> A separate package that provides handlers, sources, or a view binding.
> A handler set may be the result of a factory call made once per run.
> The core keeps no state between instances.

Not tested: two canvases, or two runs sharing one factory instance.

[f]: ../findings.kb/subscription-owned-resource.md
