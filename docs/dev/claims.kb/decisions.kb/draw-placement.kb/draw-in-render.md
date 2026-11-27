---
label: DRAW_PLACEMENT_IN_RENDER
standing: open
why:
  - ../../findings.kb/draw-in-render-count.md
---

# `render` draws, and coalesces to the frame itself

`render` receives the model or view after each drain and draws. To draw
once per frame it must coalesce: remember that something changed and
draw on the next animation frame. This is what F8's last sentence
already says.

What it keeps: F8 as written, and a core that knows nothing about
frames.

What it costs: drawing in `render` naively gave four draws for two
frames ([finding][count]), so every renderer must write its own
coalescing, which the spike did not try. The draw never appears as
data, so only a fake device can check it.

What it would change in `SPEC.md` if chosen: nothing.

[count]: ../../findings.kb/draw-in-render-count.md
