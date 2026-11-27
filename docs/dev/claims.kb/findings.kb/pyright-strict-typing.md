---
label: PYRIGHT_STRICT_TYPING
standing: bare
verify: cd spikes/python-types && uv sync && uv run pyright && uv run pytest -q
---

# Which typing requirements hold in Python under pyright strict

Under pyright 1.1.414 in strict mode, on Python 3.13, the typing
requirements T1, T2 and T3 all hold, for all three reply-routing designs
(first-order, Elm-style, constructor tag), with no annotation beyond the
parameter types of `update` and `subscriptions`, where every message is
routed (the T3 bullet below).

- **T1.** A non-exhaustive `match` is reported at the `match`, naming the
  unhandled variant: `Unhandled type: "Stepped"`. That is better than
  TypeScript, which names the whole function.
- **T2.** A handler set built for a narrower union than the program emits
  is rejected at `run`. The error is a variance error whose last line
  names the missing member (`"Beep" is not assignable to "RandomInt"`).
  Handler sets are keyed by class, so two adapters cannot collide on a
  name.
- **T3.** `Program(init=..., update=..., subscriptions=...)` infers its
  model, message, command and subscription types through two levels of
  routing and a `batch`, for a program in which every message is routed
  by some command or subscription. A message that nothing routes drops
  out of the inferred message type and needs an annotation
  ([inference][mi]).

The first-order design needed two workarounds in the core to get there:
a `LiteralString` bound on the tag, and covariance declared by hand,
because Python 3.13 dataclasses make a type parameter invariant.

Evidence: [per shape, T1 to T3][shape].

[mi]: python-message-type-inference.md
[shape]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
