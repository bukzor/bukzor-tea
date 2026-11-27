---
label: PYTHON_REPLY_VARIANCE
standing: bare
verify: |
  cd spikes/python-types && uv sync -q && uv run pyright &&
  rm -rf trash/noexpect && mkdir -p trash/noexpect &&
  sed 's/  # pyright: ignore\[[A-Za-z, ]*\]//' tests/type_checks.py > trash/noexpect/type_checks.py &&
  uv run pyright trash/noexpect/type_checks.py | grep -q 'Parameter 1: type "str" is incompatible with type "int"'
---

# A handler with the wrong reply type is rejected only if the leaf's reply type is invariant

In Python, registering a handler for `RandomInt` that replies with a
`str` is a type error, because the leaf class declares its reply type
`R` in both argument and return position. The error reads that the
handler's `Reply[str]` is incompatible with the leaf's `Reply[int]`.

The spike found this the hard way. With `R` covariant on the leaf,
`handler(RandomInt, bad)` solved `R` as `int | str`, a type wide enough
for both, and accepted the handler. Making `R` invariant, by giving the
leaf a method that takes and returns it (`reply_witness`), closed it.
The covariant state is the spike's account only: it is the state before
the fix, and the check above covers the state after it.

This is the Python counterpart of a rule TypeScript gets from its
handler types for free. It matters for T2: a handler set is only as
trustworthy as the match between a leaf and the reply its handler
sends.

Evidence: [Python types, two holes][py].

[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
