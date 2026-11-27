---
label: PYTHON_CLASS_PROTOCOL
standing: bare
verify: |
  cd spikes/python-types && uv sync -q &&
  uv run pyright probes/class_only_protocol.py | grep -q '"mro" is not present' &&
  uv run pyright probes/class_only_protocol.py | grep -q 'Type of "a(Stepped, 3)" is "Any"' &&
  uv run mypy probes/class_only_protocol.py | grep -q 'missing following "CtorA" protocol member' &&
  uv run mypy probes/class_only_protocol.py | grep -q 'Revealed type is "class_only_protocol.Stepped"'
---

# A protocol only classes satisfy rejects functions, but pyright then loses the message type

In Python, a protocol that only classes can satisfy (a `__call__`
plus `mro`, `__subclasses__` or `__bases__`) rejects an ordinary
function in both pyright and mypy, which is the static form of "the
route must be a class". The two checkers then part.

- pyright: the call `a(Stepped, 3)` is solved to `Any`, so the message
  type is lost. That breaks T3 in the one place the routing uses it.
- mypy: it solves the call to `Stepped`, and also rejects a wrong reply
  type and a two-argument class.

The spike's constructor-tag shape therefore types its constructor as an
ordinary `Callable[[R], M]` and checks `isinstance(ctor, type)` at
runtime. The cost is that pyright accepts a lambda as a constructor and
the rejection moves to runtime. The probe tested a plain function; a
lambda is the same kind of object to both checkers.

It bears on the constructor-tag candidate of [reply routing][rr]: in
Python, "only a core-made constructor can route" is enforced at runtime
under pyright, not by the types.

Evidence: [Python types, constructor as tag, statically][py].

[rr]: ../decisions.kb/reply-routing.kb/constructor-tag.md
[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
