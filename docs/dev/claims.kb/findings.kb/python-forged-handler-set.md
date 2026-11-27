---
label: PYTHON_FORGED_HANDLERS
standing: bare
verify: |
  cd spikes/python-types && uv sync -q && uv run pyright &&
  grep --after-context=3 'def p1_forged_handler_set' tests/type_checks.py | grep -c 'run(ct.app, Handlers({}), keyboard.sources)$'
---

# Python's raw `Handlers({})` can claim any handler set

In Python, constructing `Handlers({})` directly gives a value the
checker accepts as the handler set for any program, so `run` then needs
no real handler. The spike's `p1_forged_handler_set` passes strict
pyright with no expected error, which is the check above. Only the
`handler()` function, which ties a handler to its leaf class and its
reply type, should be public; `Handlers` itself should not be
constructible by users.

The python-types spike has no equivalent of TypeScript's optional-brand
hole for commands, because its `Cmd` is nominal; a bare `Keydown()` is
not a `Cmd`. In that spike's core this hole is the one place a forged
value passes, and it sits on the handler side. The integrated core adds
one on the command side: its public node classes let a hand-built
`Batch` pass as any command ([forged batch][pyb]). Compare
[the TypeScript hole][ts].

Evidence: [Python types, two holes][py].

[ts]: forged-node-literals.md
[pyb]: python-forged-batch-node.md
[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
