---
label: ACCEPTANCE_PYTHON_PROGRAMS
standing: agent
why:
  - ../python-implementation.md
---

# Three acceptance programs and one test host exist only in the browser

A Python port cannot meet programs 2 and 3, or "Node with no DOM shim",
as written, so the spec should say a port writes counterparts.

> [!DRAFT] agent-authored 2026-11-27, vetoable

The acceptance test lists:

> 2. A frame-driven WebGPU loop.
> 3. An IndexedDB load and save.
>
> ... The keydown and frame sources are implemented outside the core. ...
> The core's tests pass in Node with no DOM shim.

WebGPU, IndexedDB, keydown and frame sources, and Node are all browser or
JavaScript things ([Python types][pt]). The Python spikes ran only
program 1, the nested counter, and never examined the others, so this
edit states the need and does not choose substitutes.

Proposed addition at the end of the acceptance list:

> A port to another language meets the same criteria with programs of
> the same shape in place of 2 and 3 (a frame-driven source that owns a
> resource; an asynchronous load and save with plain and flavored
> handlers), keeping its sources outside its core, and runs its tests
> on the language's ordinary test host with no graphical environment.

What the Python counterparts are is open; the spikes did not choose any.

[pt]: ../../../../spikes/python-types/README.md#spec-sentences-true-only-of-typescript-or-javascript
