# Handoffs for `typescript/` following the Python

> [!DRAFT] agent-authored 2026-12-08 by `typescript-port`, vetoable.

Each file here is one sub-agent's unit of work toward the plan, `../port.md`:
the brief, then the agent's own record and report. Belongs here: work one agent
can finish in one sitting (60 minutes or less), scoped to named files. A handoff
file holds only what has no other home, and links to the rest.

## Protocol

1. The coordinator, `typescript-port`, writes the file before launch:
   `required-reading:`, `blocked-by:`, and a **Problem Statement** with the
   goal, the scope as a file list, and the decisions already made.
2. The agent keeps it current: **Steps** as checkboxes (`[~]` started, `[x]`
   finished), **Decisions** with reasons, **Open Questions**. At the end, a
   **Final report**: check results, deviations from the brief, where each
   result lives, and what you would now remove or simplify. Then it sets
   `status: done`, commits, and replies with the path only.
3. The brief (frontmatter, Problem Statement) is the coordinator's: edit only
   your own sections, in place, in 60 lines or fewer.

## Every agent, every task

- Read first: the repository's `/CLAUDE.md`, `../port.md` ("Decisions for
  every unit"), then the brief's `required-reading:`.
- The reference is the Python and `spec/` at commit `3cab9bb`, exported clean
  to `/trash/3cab9bb/` (`python/`, `spec/`). Read that, not `/python/` or
  `/spec/` in the working tree, which another session is changing.
- The owner's standard is `/python/.claude/rationalize.kb/CLAUDE.md`, "The
  standard", "The program is the reader", "Minimality": it holds for
  TypeScript too. Names follow the Python's where TypeScript lets them. Where
  they cannot, the module says why in a line, and the unit's Final report
  lists it for `typescript/README.md`.
- A test earns its place by the owner's bar in
  `~/.claude/must-read.kb/before/writing-tests.md`: replay of the traces is
  the main check, so port a Python test only where it catches a break that no
  trace would, or one TypeScript is prone to (equality, keys, a refusal).
  A refusal by the checker is a line with `// @ts-expect-error`, which
  `pnpm check` holds to.
- No `any`, no `as` cast to get past the checker, no `@ts-ignore`; a
  `@ts-expect-error` only to show a refusal.
- Stay inside the brief's file list. Siblings run at the same time on other
  files.
- Commit your scope's paths as each step lands, and your handoff file at the
  end, by path: `git commit-files PATHS -- -m MSG`, from the repository root,
  the message starting `typescript NNN:`. Never commit bare, and never stage or
  commit a path outside your scope. On an `index.lock` collision, retry. Do
  not push; the coordinator does.
- Finish with `pnpm check` and `pnpm test`, from `typescript/`, clean.
- Run builds and checks in the foreground. Never end your turn waiting on a
  background job.
- Scratch goes in `/trash/bridge-024/NNN/`, by your unit's number.
- A fault you find in the Python or the spec: stop working around it, write it
  in Open Questions, and say so in your reply. It is the finding worth most.
