# Sub-agent handoffs for exploring the spec's design space

Each file here is one sub-agent's unit of work toward the parent plan,
`../design-space-exploration.md`. It carries both directions of the handoff:
the coordinator's brief, then the agent's own record and report. Belongs here:
an exploration one agent can finish in one sitting (≤60 min), scoped to one
`spikes/<slug>/` directory. Does not belong: design (`../SPEC.md`), or findings
(the spike's `README.md`).

A handoff file holds only what has no other home: what the unit was asked, how
far it got, what it chose and still doubts.

## Protocol

1. The coordinator writes the file before launch. The launch prompt is only
   "do the task in {path}".
2. The agent keeps its own sections current: **Steps** as checkboxes (`[~]` on
   starting, `[x]` on finishing) so an interrupted unit can resume;
   **Decisions** with reasons; **Open Questions**; at the end a **Final
   report**: check results, deviations from the brief, pointers to where each
   result lives. Then it sets `status: done`, commits, and replies with the
   path only.
3. While open, a later instruction is an in-place edit of the brief and the
   message "reread {path}". Once done the file is frozen; a correction is a new
   unit.

## Every agent, every task

- These are explorations, not implementations. The spec is a draft and the
  plan's hypotheses are the coordinator's guesses: test them, do not obey
  them. Evidence against a hypothesis is the most valuable thing you can bring
  back; lead with it.
- Read first: the brief's `required-reading:`.
- Your brief's scope is yours alone (for a spike unit, its spike directory);
  write nowhere else except your handoff file. Never edit `SPEC.md`, the plan,
  or a sibling's files.
- A unit that writes into `docs/dev/claims.kb/` runs no spike: its findings
  home is the ledger, its check is `llm.kb-validate` on its own files plus
  each `verify:` command it wrote, and the spike rules below do not apply.
- Findings go in `spikes/<slug>/README.md`: the answer to the brief's question
  first, then the evidence with the exact command that reproduces it, then
  what you would change in the spec and why. State what you did not test.
- Code spikes are self-contained pnpm packages (own `package.json`, strict
  `tsconfig.json`, committed lockfile; no workspace root). Node 22.21 and pnpm
  are installed. Public package installs and public docs are fine.
- Python spikes are self-contained `uv` projects (own `pyproject.toml`,
  committed `uv.lock`), checked with `uv run pyright` in strict mode and
  `ruff`; they finish with those and their tests clean, in place of `tsc`. An
  expected type error is asserted with `# pyright: ignore[rule]` under
  `reportUnnecessaryTypeIgnoreComment`, and quoted in the README.
- A finished sibling's spike is evidence, not a base: read it where your brief
  names it, never import from it or edit it.
- A compile error that the design is supposed to produce is asserted with
  `// @ts-expect-error`, and its actual message is quoted in the README, since
  readability of errors is a finding.
- Finish with `pnpm exec tsc --noEmit` and the spike's tests clean, in the
  foreground. Never end your turn waiting on a background job.
- Stage your paths as you finish each step. Before handing back, commit your
  spike and your handoff file together, path-scoped:
  `git -C <repo> commit-files spikes/<slug>/ docs/dev/design-space-exploration.kb/<file> -- -m '...'`.
  Siblings share the index: never commit bare, never touch a path outside your
  scope, retry on an `index.lock` collision. Do not push.
- Scratch goes in your spike's `trash/` (gitignored).
- Edit only your own sections of the handoff file, in place, ≤60 lines.
