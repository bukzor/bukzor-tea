---
label: PYTHON_MESSAGE_INFERENCE
standing: bare
verify: |
  cd spikes/integrated-python && uv sync -q && uv run pyright &&
  grep -q 'def i6_own_message_inferred_as_never' type_checks.py &&
  mkdir -p trash/probe &&
  cat > trash/probe/p.py <<'PY'
  from dataclasses import dataclass
  from typing import Never, assert_type

  from tea import NONE, Program


  @dataclass(frozen=True)
  class Inc: ...


  def update(msg: Inc, model: int):
      return model, NONE


  p = Program(init=(0, NONE), update=update, subscriptions=lambda m: NONE)
  assert_type(p, Program[int, Never, Never, Never])
  assert_type(p, Program[int, Inc, Never, Never])  # pyright: ignore[reportAssertTypeFailure]
  PY
  printf '%s\n' '{"include":["p.py"],"extraPaths":["../.."],"typeCheckingMode":"strict","pythonVersion":"3.13","reportUnnecessaryTypeIgnoreComment":"error"}' > trash/probe/pyrightconfig.json &&
  uv run pyright -p trash/probe/pyrightconfig.json
---

# Under pyright, a Python program's message type is inferred from where messages are produced, so a message nothing routes drops out

This narrows the claim that T3 holds in Python. pyright infers the
message type of `Program(...)` from the commands and subscriptions that
route into it, not from the type of `update`'s first parameter. A message
that no command or subscription routes, such as one dispatched only from
outside the program, is left out of the inferred union, and when none is
routed the message type is `Never`: an `update` over an `Inc` message
with no routed commands is inferred as `Program[int, Never, Never, Never]`.
The loop then rejects `dispatch(Inc())` as the wrong type.

It is a property of the core's `Program`, not only of the declared
combinator: the combinator's keyed list, whose own `Add | Remove`
messages are routed by nothing, is solved as `Never` unless the program
variable is annotated. The keyed list and the GPU program need that
annotation. So the pyright result "no annotation beyond the parameter
types of `update`" holds for a program in which every message is routed
by something, and not otherwise. A keyed list's id function must also be
annotated, because a lambda's parameter is not inferred before the
parent's own state type is solved.

Evidence: [Python README][py].

[py]: ../../../../spikes/integrated-python/README.md#answer
