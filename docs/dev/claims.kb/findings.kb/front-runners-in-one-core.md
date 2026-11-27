---
label: FRONT_RUNNERS_IN_ONE_CORE
standing: bare
verify: |
  (cd spikes/integrated-typescript && pnpm install --silent && pnpm exec tsc --noEmit && pnpm test >/dev/null) &&
  (cd spikes/integrated-python && uv sync -q && uv run pyright && uv run ruff check . &&
    uv run ruff format --check . && uv run pytest -q)
---

# Every front-runner fits in one core per language, with no two in conflict

One TypeScript core and one Python core each take every recommended
answer at once: constructor-tag routing, the reply type on the leaf,
identity by request and route, a synchronous drain, cancel functions,
dropped late replies, fail-stop with a recorded error, a subscription
that owns its resource, and a draw command. A declared-children
combinator sits beside each, on the public surface only. Both build
clean under their strict checker (`tsc` 5.9.3, 13 tests; pyright 1.1.414,
24 tests), and both run the first acceptance program hand-routed and
declared, and the GPU program against a fake device.

Each core changed a front-runner a little to fit, and none of the
changes is a conflict:

- TypeScript: the leaf phantom replaces the effect pair, so a command is
  `cmd(leaf)` on a leaf type that extends `Desc<Reply>`. A per-source
  `on` flag drops a removed source's late reply. The handle gains
  `failure()`. The declared combinator needs a constructor per child.
  The core checks that a handler's return is a function before it keeps
  it as a cancel ([void return][cancel]).
- Python: a keyed route is `at(Row, id)`, a frozen dataclass, so it
  compares, hashes and pickles. A command with no reply is
  `CmdLeaf[Never, ...]` and needs no route. `Loop(...)` starts in its
  constructor.

Not covered by either core: Effect handlers, workers, the third
acceptance program, a real device or real frames, and (Python) mypy.

Evidence: [TypeScript README][ts], [Python README][py].

[cancel]: void-handler-return-as-cancel.md
[ts]: ../../../../spikes/integrated-typescript/README.md#questions-from-the-brief
[py]: ../../../../spikes/integrated-python/README.md#the-build
