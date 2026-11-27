---
label: PYTHON_ROUTE_PICKLING
standing: bare
verify: cd spikes/python-types && uv sync && uv run pytest -q tests/test_values.py
---

# When Python commands compare equal and survive pickling

In Python, all three reply-routing designs give commands that compare
equal by `==` and survive a pickle round trip, provided every route is a
module-level name.

- A string tag (`Tagged("Step", ...)`) and a constructor tag (the
  message class, `Stepped`) are data.
- An Elm-style mapper that is a named module-level function is also
  comparable and picklable, because Python pickles functions by their
  qualified name.
- A lambda or closure as a mapper breaks equality and does not pickle.

So in Python, Elm-style's loss of serialization reduces to the cost of
a lambda. What none of them gives is serialization without a shared
codebase: a class or function reference is not data to JSON or to a
TypeScript peer.

Only an in-process round trip was tested.

Evidence: [Q2 and D2][q2], [answer][answer].

[q2]: ../../../../spikes/python-types/README.md#q2-and-d2-is-frozen-dataclass-hash-enough
[answer]: ../../../../spikes/python-types/README.md#answer
