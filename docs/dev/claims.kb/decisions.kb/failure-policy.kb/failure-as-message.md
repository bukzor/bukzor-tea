---
label: FAILURE_POLICY_AS_MESSAGE
standing: open
why:
  - ../../findings.kb/effect-never-error-type.md
  - ../../findings.kb/effect-defects-swallowed.md
  - ../../findings.kb/prior-art-failure-policies.md
---

# The core catches a throw and gives it to `update` as a message

When a handler or source throws, the core catches the error and delivers
it to the program as a message, so `update` decides what a failure means.
This is the spec's other branch of D3, "becomes a message". No spike built
it, so everything below is argued from the libraries read and from what
the Effect flavor already does.

What it keeps:

- A program can recover. A failed save becomes a "save failed" state
  instead of an ended program.
- Failures reach `update` as data, in the same stream as every other
  input, so a test replays them. The Effect flavor already works this
  way for typed failures: its error type must be `never`, so every
  failure is mapped to a reply inside the handler
  ([never][never]).
- Precedent: redux-loop turns a failure into an action when the command
  names a `failActionCreator`, and effect-tea turns an expected failure
  into a message ([prior art][pa]).

What it costs:

- The core needs a message to deliver. Either each command names a failure
  constructor (redux-loop's way, which puts a function or a route in every
  command), or the program declares one global failure message, which
  every program must then handle.
- It cannot cover a throw from `update`: `update` is the thing that broke,
  and delivering the error to it again repeats the failure.
- Defects inside an Effect handler are not a typed failure, so they would
  need the same observer and the same catch; the flavor's `never` check
  does not see them ([defects][defects]).
- An error object is not plain data (F2): it cannot be cloned, compared
  or replayed without a conversion the spec has not defined.
- It leaves undefined what a throw from `render`, `observe` or a source
  does.

What it would change in `SPEC.md` if chosen:

- D3, resolved: "A throw from a handler or source is delivered to
  `update` as a message of the program's declared failure type."
- F2: say what a failure message holds, since an `Error` is not data.
- A command or program type gains a failure slot, which reaches T2, the
  check that handlers are complete.

[never]: ../../findings.kb/effect-never-error-type.md
[defects]: ../../findings.kb/effect-defects-swallowed.md
[pa]: ../../findings.kb/prior-art-failure-policies.md
