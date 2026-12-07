# Handoffs for rationalizing the Python

Each file here is one agent's unit of work toward `../rationalize.md`: the
coordinator's brief, then the agent's own record. A handoff file holds only what
has no other home: what the unit was asked, how far it got, what it chose and
still doubts. What the code is belongs in the code.

## The standard

The owner's, verbatim (2026-12-05):

> lines of python should "read into english" as sensical statements.
>
> good example:
>
>     class Response:
>         number: RequestNumber
>
> read into english: "Every response has a number, which is a RequestNumber."
>
> bad example:
>
>     class Request:
>         response_as: Kind[Message]
>
> read into english: "Every request has a 'response as', which is the kind of a
> message."
>
> These are examples, meant to clarify, not to define your task.

So: read each line you write or keep aloud as a statement about the thing. If
the statement is false, vague, or needs a paragraph to defend, the code is
wrong: rename it, retype it, or remove it. The goal is minimality and
rationality. Prefer deleting a type, field, parameter or special case to
explaining it. Start from a plain-English account of what a thing is and does,
and let its name and type follow.

Also the owner's: no bare `str` or `dict` where a checked type could stand; a
program is a frozen dataclass implementing an interface the checker checks; no
type that can be removed without losing clarity or type safety.

## The program is the reader

> [!DRAFT] agent-authored 2026-12-06, vetoable: extrapolated at the owner's
> request from the two rulings beneath it.

The library is read through the programs written against it. So judge every
name, module boundary and type where a program uses it: a line of user code
should read into English as a true statement, by someone who knows nothing of
the library's insides. Minimality counts what the program's reader must know
and read, not the library's lines. A class with one field, or a module that
only re-exports, is doing something useful when user code reads worse, or must
know more, without it.

> [!@bukzor] 2026-12-06: "the {{package}}/{{package}}.py pattern, albeit novel,
> is self-consistent and i plan to use it as my pattern for denoting public
> api, as a more rational alternative to __init__.py. without it, all callers
> need too much knowledge of internals, imo. plus i like how "tea.Machine"
> reads."

> [!@bukzor] 2026-12-04, on `World`, which has one field: "I like
> World.now:Instant. Instant, on its own, seems less intelligible."

> [!@bukzor] 2026-12-06: "It matters how the user code reads, and
> module/interface naming/structure is part of that."

So `tea/tea.py` is what a program is written with, whole: a program names the
library only through it (`from tea import tea`; `tea.Machine`). A host, a test
or a tool imports what else it needs from the module that defines it
(`from tea.pump import Pump`); the owner, 2026-12-06: "remove items from
te4a.py that are only "exerntally" used by tests". A test is the sibling of
what it tests (`x.py`, `x_test.py`), and `tea/` imports nothing above it.

## Minimality

The owner's, verbatim (2026-12-05):

> minimality: delete any code that's not doing anything useful, not required
> for any "acceptance criteria"
> only exception: if we have upcoming work "soon" that will clearly need the
> capability -- in that case add that capability as an acceptance criterion

> [!@bukzor] 2026-12-06, clarifying: "yes we should remove anything that's not
> useful now, and not clearly useful in slightly-more-generalized context"

So two tests keep a thing: it is useful now, or it is clearly useful once the
present case is generalized a little. Neither "it might be needed" nor "it was
needed" passes.

The acceptance criteria are in `../rationalize.md`. Code that none of them
needs is deleted, not kept for later. If you believe something unneeded today
is clearly needed soon, do not keep it on your own warrant: name it in Open
Questions as a proposed criterion.

> [!@bukzor] 2026-12-06: "i don't know if 'smaller' is the right goal. often
> making things simpler means more, simpler pieces, which needs more lines".
> So minimality is about what each piece does, not the line count: nothing
> useless, no special cases, each piece understood alone.

## Protocol

1. Work from your handoff file and keep it current: **Steps** as checkboxes
   (`[~]` started, `[x]` finished), **Decisions** with reasons, **Open
   Questions**. End with a **Final report**: check results, deviations from the
   brief, what the wire (the trace's JSON) became if it changed. Then set
   `status: done`, commit, and reply with the file's path and at most 150 words.
2. The brief (frontmatter, Problem Statement) is the coordinator's. Edit only
   your own sections, in place, at most 60 lines.

## Every agent, every task

- Read `~/.claude/must-read.kb/before/writing-python-code.md` and
  `python/README.md` first, then your brief's `required-reading:`.
- Write only inside `python/`, and only the files your brief lists. `spec/`,
  `docs/` and the traces are other writers': report what they now owe.
- Other agents share the git index. Stage often (`git add PATHS`); commit only
  with `git commit-files PATHS -- -m MSG`, never bare. Commit in steps a
  reviewer can read one at a time.
- The checks, run from `python/`:
  `uv run basedpyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q`.
  No `# type: ignore`, `# pyright: ignore`, `cast`, or `Any` to get there.
  Every test passes; none fails by intent.
- Scratch goes in the repo root's `trash/`.
- Run checks in the foreground, and never end your turn waiting on a job.
