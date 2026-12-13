# Sub-agent handoffs for the process trials

Each file here is one sub-agent's unit of work toward the parent plan,
`../process-trials.md`. The protocol, and what every agent does on every
task, is `../driver-script.kb/CLAUDE.md`, read as if it were this file,
with two differences:

- The tree a unit may write and launch runs on is `trials/`, always as
  `uv run ratchet --root trials ...`. `questions/` stays untouched.
- `expected.yaml` here says what each trial should end as. It is written
  before the trial runs and never edited after; nothing under `trials/`
  names it.
