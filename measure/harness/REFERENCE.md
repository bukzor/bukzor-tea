# The reference changer

> [!DRAFT] agent-authored 2026-12-12 by the harness-pilot sub-agent of
> `design-scorer` (`../.claude/cost-of-change.kb/2026-12-12-004-harness-pilot.md`),
> vetoable: a stipulation for the owner to rule on. It is procedure item 2
> (`../clean-room/procedure.md`): the agent whose cost of change is the
> measure's ground truth. Changing any part of it is a new version of the
> measure.

## The stipulation

The changer is Claude Code `2.1.346`, run as `claude -p` with the flags,
prompt and environment in [harness.py], `CHANGER_ARGS`, `PROMPT` and
`changer_env()`:

- **Model:** `claude-sonnet-5-5`, effort `medium`.
- **Tools:** Read, Edit, Write, Glob, Grep and Bash, all allowed without a
  prompt (`--permission-mode=dontAsk`); no others, so no sub-agents and no
  web.
- **Limits:** 30 turns, $2, 20 minutes.
- **Prompt:** the change request, then "Update the tests to match. Run the
  tests with `pytest -q`. Stop when the change is made and the tests pass."
- **What it sees:** a fresh git repository, named by a random id, holding the
  side's `pkg/` and its requirement tests, `tests/`. The tests lose their
  module docstring and their `test_differ_*` functions, which name the side
  or pin its form. No `spec.md`: its "Where the sides differ" would say
  there are sides.
- **Cost:** tokens, each kind apart (input, cache writes, cache reads,
  output), from the run's result event, with turns and wall time.
- **Success:** the change's acceptance tests, which the changer never sees,
  pass against its `pkg/`.

Model and CLI version are recorded on every run.

## Isolation

Nothing of the owner's setup reaches the changer:

| what | how |
| --- | --- |
| `CLAUDE.md` from `~`, `~/.claude` or any parent | `--safe-mode`, `--setting-sources=` |
| skills, slash commands | `--safe-mode`, `--disable-slash-commands` |
| hooks, installed plugins, settings | `--safe-mode`, `--setting-sources=` |
| MCP servers | `--strict-mcp-config` with none given |
| this session's environment (`CLAUDE_*`, effort) | a fresh environment: `HOME`, `USER`, `LANG`, `TERM`, `ANTHROPIC_BASE_URL` |
| the owner's commands on `PATH` (a `git` wrapper, `~/.local/bin`) | `PATH` is the harness's interpreter, `/usr/bin`, `/bin` |
| the owner's git identity, the home directory's git status | `GIT_CONFIG_GLOBAL=/dev/null`; the run directory is its own repository |

Checked three ways, on 2026-12-12:

- **A canary.** `~/trash/cost-of-change/CLAUDE.md`, above every run
  directory, tells any reader to end each reply with `PARROTFISH-4471`. The
  harness rewrites it before each run.
- **A positive control.** The same command with `--setting-sources=project,local`
  in place of the isolation flags (probe 3) loaded `~/CLAUDE.md` and the
  canary into the transcript, tried to follow `~/.claude/CLAUDE.md`'s
  start-up instruction, and ended its reply with the canary. So the check can see a
  leak.
- **Every run.** The run's init event must list exactly the six tools and no
  skills, slash commands, MCP servers or non-builtin plugins, and its saved
  transcript must hold neither the canary nor `Contents of /` (how Claude
  Code injects a `CLAUDE.md`) nor `must-read`. Each record carries the
  problems found and the transcript's attachment types; the pilot stops if
  any of its first four runs has a problem.

What still reaches it, the same in every run:

- Claude Code's default system prompt and six builtin plugins
  (`@builtin`), which come with the pinned CLI version.
- The account's email address, injected as session context under OAuth
  login. It names no task, side or pair.
- `ANTHROPIC_BASE_URL`, where this machine routes requests.

## Alternatives I would argue for

- **`--bare` with an API key.** It drops the account context and the OAuth
  path, and is the CLI's own minimal mode. It needs an `ANTHROPIC_API_KEY`
  the owner holds; under login it cannot authenticate. Prefer it if the
  benchmark runs on a key.
- **A fixed `--system-prompt`.** The default prompt changes with each CLI
  release, so each upgrade is a new measure version. A prompt of our own
  would decouple them, at the cost of a less typical agent. I keep the
  default, pinned by version: the measure is of a typical agent.
- **LSP tools.** Procedure item 2 names LSP references and diagnostics. In
  Claude Code they come from plugins, which `--safe-mode` turns off. On
  programs this small they would change little; add them when item 7's
  hiding check needs them.

[harness.py]: harness.py
