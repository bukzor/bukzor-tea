---
label: MYPY_STRICT_TYPING
standing: bare
verify: >-
  cd spikes/python-types && uv sync &&
  (uv run mypy src tests --disable-error-code no-untyped-def || :)
---

# Which typing requirements hold in Python under mypy strict

Under mypy 2.4.1 in strict mode, on the same code that passes pyright
strict, T3 fails, and with it T2 silently switches off. The command
reports 11 errors.

- **T3 fails.** Strict mypy requires a return annotation on every
  function, so each `update` and `subscriptions` must name its command
  and subscription types. Left unannotated, a program's types become
  `Any`.
- **T2 then checks nothing.** With the program's types `Any`, a handler
  set missing a handler is not reported.
- **First-order routing fails.** mypy widens `tag("Step", ...)` to
  `Tagged[str, Any]` and does not narrow on the tag in a `match`.
- mypy agrees with pyright on two mistakes only: a handler with the wrong
  reply type, and a subscription used as a command.

Evidence: [mypy][mypy].

[mypy]: ../../../../spikes/python-types/README.md#mypy-241-strict
