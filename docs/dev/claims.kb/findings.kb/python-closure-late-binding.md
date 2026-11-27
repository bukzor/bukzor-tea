---
label: PYTHON_LATE_BINDING
standing: bare
verify: >-
  cd spikes/python-loop && uv sync && uv run python mutate.py late-binding &&
  ! (cd trash/late-binding && uv run --project ../.. pytest -q) &&
  ! uv run ruff check --select B023 trash/late-binding/tea.py &&
  uv run ruff check --select B023 tea.py &&
  echo '{"typeCheckingMode":"strict","pythonVersion":"3.13"}' > trash/late-binding/pyrightconfig.json &&
  (cd trash/late-binding && uv run --project ../.. pyright tea.py)
---

# A per-command closure transliterated into a Python loop shares the last command's variables

A line-for-line port of the TypeScript loop gives every command in a batch
the same reply state. In TypeScript, `for (...) { let done; let cancel; ... }`
makes fresh variables each iteration. In Python a closure captures the
variable, not the iteration, so every reply closure in a batch sees the
last command's `done`, `cancel` and `send`.

The visible result: the first reply goes out tagged as the second command,
and the second reply is dropped as a duplicate. The loop's test fails with
`[Tagged(tag='b', value=1)] != [Tagged('a', 1), Tagged('b', 1)]`. The fix is
one function per command, so each gets its own scope.

Which tools catch it:

- ruff's bugbear rule against functions that do not bind a loop variable
  (selected as `B023` in the command) flags the faulty version. It is
  off by default, so a project has to enable the `B` rules.
- pyright in strict mode reports nothing on it. The type checker cannot
  help here.

The command builds the faulty version as a scratch copy and checks all
three: the test fails, that rule fires on it and not on the real loop, and
pyright is clean on it.

Evidence: [point 1][pl].

[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
