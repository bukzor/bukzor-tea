# Cases: each part of the process shown to meet its criteria, in seconds

[!DRAFT] agent-authored 2026-12-13, 25182370, vetoable. Supersedes the
rounds of `process-trials.md` as the way the process is tried.

> [!@bukzor] 2026-12-13, 25182370: "you're thinking too concretely
> about the acceptance criteria and the testing methodology / devise
> synthetic test cases of subsystems that prove the subsystem meets
> acceptance criteria. / writing C code surely isn't an essentially
> complexity, in that framing. / more, optimize agressively for
> iteration speed. / designing things such that an iteration
> *necessarily* needs to wait up to ten minutes is crazy to me."

## What changed

The rounds tried the whole process at once on questions made to look
real: twenty runs in series to learn one thing, with the thing under
test (does a too-big question get decomposed) bought by making work
that is really slow. Every failure the rounds found was in one part,
and would have shown in a case of that part alone.

## The parts, and what a case of each is

| part | what it must do | a case | costs |
| --- | --- | --- | --- |
| the machinery (`ratchet` lint, derive, next, drive, tripwires) | take any tree and any run's leavings to the right state, stop or commit | a tree, a scripted stand-in for the model that leaves given files, and the state, stop line and commits expected | no model; milliseconds |
| one role (`task-propose`, `-work`, `-accept`) | from one directory state, leave the records its definition says | a small fixture tree, one headless run of the role on it, and a script that reads what it left | one run, about 20 s and 10 cents; cases run side by side |
| the driving party | call `drive`, and do with each stop what its brief says | scripted `drive` outputs, one headless manager, and what it should have recorded | one cheap run; no task runs |

A case isolates its condition by construction, never by real cost. Too
big is a question whose `result-form` is null, or whose givens say what
each part costs; not a slow computation. Composition is a fixture whose
sub-questions are already answered. A planted flaw is a fixture, with
the acceptor the only run.

A role is a model, so a role case passes at a rate: run it N times side
by side and report k of N. The whole suite is one command, and must
finish in about a minute of wall time.

## Units

- [ ] [The harness](process-cases.kb/2026-12-13-000-the-harness.md):
      the stand-in model for machinery cases, the runner for role
      cases, and the first cases, taken from failures already seen.
- [ ] Cases from `process-trials.kb/what-the-failures-share.md`: each
      failure it predicts becomes a case before it becomes a fix.
- [ ] One case or more per requirement in
      `problem-solving-process.kb/design.kb/requirements.kb/`, and a
      table of which requirement has none.

## Success

`uv run cases` (or what the harness names it) prints, per case, pass or
k of N, in about a minute; and a change to the process is tried by
running it, not by driving a tree.

A whole-tree round stays possible, as the rarest and last test: once,
after the cases pass, on the neutral copy of a set.
