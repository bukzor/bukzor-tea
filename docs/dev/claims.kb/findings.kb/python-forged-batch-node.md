---
label: PYTHON_FORGED_BATCH
standing: bare
verify: |
  cd spikes/integrated-python && uv sync -q && uv run pyright &&
  ! sed -n '/def a5_forged_node/,$p' type_checks.py | grep -q 'pyright: ignore' &&
  uv run python -I -c '
  import sys; sys.path.insert(0, ".")
  from adapters import Dice, Keyboard, Keydown
  from program1 import Stepped
  from tea import NONE, Batch, Loop, Program
  def update(msg: Stepped, model: None):
      return model, Batch((Keydown(),))
  loop = Loop(Program(init=(None, NONE), update=update, subscriptions=lambda m: NONE), Dice(1).handlers, Keyboard().sources)
  try:
      loop.dispatch(Stepped(1))
  except LookupError as e:
      assert "no interpreter for Keydown" in str(e)
  else:
      raise SystemExit("no LookupError")
  '
---

# In the integrated Python core, a hand-built batch node passes as any command

A hand-written `Batch((Keydown(),))`, holding a subscription, type-checks
as a command under pyright strict and skips T2, because the core's own
node classes are public and untyped inside. At runtime the loop finds no
handler for `Keydown`, raises `LookupError: no interpreter for Keydown`,
and fail-stops. So the forged-node hole is not TypeScript-only. A bare
`Keydown()` is still not a command, since a leaf class is nominal. The
hole is the core's own node classes, `Batch` and `Into`.

The cheap closure in Python is to make `Batch` and `Into` private, so
that only `batch`, `into` and `NONE` make nodes. That is a convention, as
`Handlers({})` is, and not a brand that a checker enforces.

Evidence: [Python README][py].

[py]: ../../../../spikes/integrated-python/README.md#answer
