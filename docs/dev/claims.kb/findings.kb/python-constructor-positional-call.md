---
label: PYTHON_ROUTE_POSITIONAL
standing: bare
verify: |
  cd spikes/integrated-python && uv sync -q &&
  uv run pytest -q program1_test.py -k 'steps_by_the_reply or keyed' &&
  uv run python -I -c '
  import sys; sys.path.insert(0, ".")
  from dataclasses import fields
  from program1 import Counter, Stepped
  from program1_declared import Row
  from tea import at
  assert [f.name for f in fields(Stepped)] == ["step"]
  assert [f.name for f in fields(Counter)] == ["msg"]
  assert at(Row, 3)("x") == Row(3, "x")
  '
---

# In Python the core calls a routing constructor positionally, so a routed message's payload field may have any name

In Python the rule that a routed message carries its payload in a field
named `value` does not exist. The core calls the constructor with the
reply as its positional argument, so the reply lands in whatever the
class's field is called: `Stepped(step)`, `Counter(msg)`. A keyed route is
`at(Row, id)`, a frozen dataclass that builds `Row(id, payload)`, and the
declared-children combinator reads the two fields back positionally with
`dataclasses.fields`. TypeScript's constructor-tag runtime builds
`{...template, value: reply}`, which is why it needs the `value` field.

The check shows the field names in the integrated Python programs, a
keyed route building its message, and the tests that route through them.

Evidence: [Python README][py].

[py]: ../../../../spikes/integrated-python/README.md#answer
