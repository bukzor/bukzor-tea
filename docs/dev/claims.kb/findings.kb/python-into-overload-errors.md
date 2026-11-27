---
label: PYTHON_INTO_OVERLOAD
standing: bare
verify: |
  cd spikes/python-types && uv sync -q && uv run pyright &&
  rm -rf trash/noexpect && mkdir -p trash/noexpect &&
  sed 's/  # pyright: ignore\[[A-Za-z, ]*\]//' tests/type_checks.py > trash/noexpect/type_checks.py &&
  uv run pyright trash/noexpect/type_checks.py | grep -c 'is not assignable to "Sub\[PanelMsg, L@into\]"'
---

# Routing into the wrong class reports against the subscription overload

In Python, `into` routes both commands and subscriptions, as two
overloads. When the user routes a command into a class that is not the
parent's message, pyright reports "no overloads match" and then explains
the failure against the last overload, the subscription one, though the
user passed a command: `"Cmd[...]" is not assignable to "Sub[PanelMsg,
L@into]"`. The error is correct and misleading.

Two functions, `into` for commands and `into_sub` for subscriptions,
would remove the noise, at the price of a second name. The spike did not
build that variant; the claim that it would remove the noise is the
spike's inference from how pyright reports overloads.

Evidence: [Python types, routing mistakes][py].

[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
