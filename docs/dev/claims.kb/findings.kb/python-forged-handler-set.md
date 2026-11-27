---
label: PYTHON_FORGED_HANDLERS
standing: bare
verify: |
  cd spikes/python-types && uv sync -q && uv run pyright &&
  grep --after-context=3 'def p1_forged_handler_set' tests/type_checks.py | grep -q 'run(ct.app, Handlers({}), keyboard.sources)$'
---

# Python's raw `Handlers({})` can claim any handler set

In Python, constructing `Handlers({})` directly gives a value the
checker accepts as the handler set for any program, so `run` then needs
no real handler. The spike's `p1_forged_handler_set` passes strict
pyright with no expected error, which is the check above. Only the
`handler()` function, which ties a handler to its leaf class and its
reply type, should be public; `Handlers` itself should not be
constructible by users.

The spike has no equivalent of TypeScript's optional-brand hole for
commands, because Python's `Cmd` is nominal; a bare `Keydown()` is not a
`Cmd`. This hole is the one place a forged value passes in the Python
core, and it sits on the handler side, not the command side. Compare
[the TypeScript hole][ts].

Evidence: [Python types, two holes][py].

[ts]: forged-node-literals.md
[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
