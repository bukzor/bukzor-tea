# Is the help overlay convincing as one boolean?

Asked 2026-12-02 by the agent that wrote the spec.

**Open:** [`spec/canvas/README.md`][canvas], the Ports table. The program's
`view` is `{"time": t, "help": h}`: the help overlay is a true-or-false beside
the shader's time, and the page decides what the overlay says.

**The question:** is that enough for you to believe the example, or should the
help text itself come out of the program as a third output, as `Scene.overlay`
does in your `app.ts`?

**If you say nothing:** it stays a boolean. The page built in wave 3 can add the
third output later without changing anything else.

**Your answer lands in:** the canvas page of the spec.

[canvas]: ../../../spec/canvas/README.md
