---
label: DRAW_PLACEMENT_DRAW_COMMAND
standing: agent
why:
  - ../../findings.kb/draw-in-render-count.md
  - ../../findings.kb/front-runners-in-one-core.md
  - ../../findings.kb/draw-device-link-is-a-name.md
---

# `update` emits a draw command from the frame message

Per-frame output is a command emitted from the case that handles the
frame message. `render` is for views.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps: one draw per frame message, whatever else arrives
([finding][count]), and draws testable by equality (Q2). It composes with
the other front-runners in both languages, where the GPU program issues
one draw per frame message through the device its subscription owns
([composition][comp]).

What it costs: a draw is only as prompt as command delivery: it needs
[the amendment][f8] that commands reach handlers within the drain, or a
draw emitted on a frame may run after the next frame. The program also
needs the device addressed by name ([the resource's home][home]), and
nothing checks the name: a draw for a device that is not listed, or whose
name is misspelt, type-checks and is dropped silently ([draw
link][link]).

What it would change in `SPEC.md` if chosen: F8's last sentence, "The
core does nothing more about render timing; coalescing renders to one
per frame is the render callback's job", is replaced by: "Per-frame
output is a command emitted from the frame message; `render` is for
views."

[count]: ../../findings.kb/draw-in-render-count.md
[f8]: ../../spec-amendments.kb/f8-handlers-run-in-drain.md
[home]: ../resource-home.md
[comp]: ../../findings.kb/front-runners-in-one-core.md
[link]: ../../findings.kb/draw-device-link-is-a-name.md
