---
label: DRAW_PLACEMENT
standing: open
---

# Is per-frame output a command from `update`, or work done in `render`?

A program that draws every frame has to say where the drawing happens.
F8 says the core calls `render` once the queue is empty, "coalescing
renders to one per frame is the render callback's job".

| | [draw command][cmd-c] | [draw in render][rend-c] |
|---|---|---|
| Draws per frame message | one | one per drain, so more when other messages arrive ([4 against 2][count]) |
| Testable by plain equality in `update` | yes, the draw is data | no, only through a fake device |
| F8's last sentence | rewritten | stays |
| Needs from the core | handlers run within the drain | nothing |

This is independent of [the resource's home][home]: either drawing style
can pair with any of its candidates.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [draw command][cmd-c]. It is the one the spike measured to draw exactly
> once per frame, and the only one whose output the Q2 tests can see.

## Ruling

[cmd-c]: draw-placement.kb/draw-command.md
[rend-c]: draw-placement.kb/draw-in-render.md
[count]: ../findings.kb/draw-in-render-count.md
[home]: resource-home.md
