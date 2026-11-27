---
label: RESOURCE_HOME_RENDER_HOLDS
standing: open
why:
  - ../../findings.kb/draw-in-render-count.md
  - ../../findings.kb/factory-resource-leak.md
---

# The `render` callback acquires and holds the resource

The program knows nothing of the device. `render` acquires it lazily,
draws, and keeps it.

The spike did not code this and rejected it on argument: the program
cannot show "GPU unavailable", has no say in re-acquisition, and `update`
tests cannot see any of it, since nothing is data. It also draws in
`render`, which draws once per drain ([finding][count]), and nobody
destroys the device on `stop`, so it needs the stop hook too.

What it keeps: the smallest program, with nothing about resources in
`update` or the model.

What it costs: testability through `update` and everything else above.

What it would change in `SPEC.md` if chosen: a stop hook on `render`, or
a statement that `render` owns its resources.

[count]: ../../findings.kb/draw-in-render-count.md
