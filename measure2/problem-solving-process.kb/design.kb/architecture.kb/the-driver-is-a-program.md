---
label: DRIVER_IS_A_PROGRAM
standing: open
holder: agent
why:
  - party-kinds.md
  - ../requirements.kb/no-standing-workers.md
  - ../goals.kb/scale-follows-trust.md
---

# Is the driver a program, with oversight only by exception?

Held meanwhile: `ratchet drive`, called turn by turn by a headless
`sitting-psp-manager` launched for one bounded unit.

The owner proposed (821bd063) a standing `psp-driver` agent, with
`psp-design`, `psp-implementation` and perhaps a manager session to chat
with, and asked that it be weighed skeptically: "If I can get better
results with less cost/effort, even if it doesn't match my vision, I
want to do that instead." Then: "do you mean that driver is literally a
dumb python script, with no oversight needed?"

The agent's position: a script, `ratchet drive`, one launch per call.
Its ground, from the first pass:

- The driver's eight steps hold no judgment; every surprise is already
  "ask the owner, never act". An agent replays its whole context each
  turn to run them.
- The session that drove was the largest cost of the pass and the only
  one with no run record. It needed a compaction, and a rewind lost
  part of it.
- A headless run reports its billed tokens, which the hand-recorded
  runs do not (`spend-counts-every-party.md`).

Oversight is by exception: the script stops and writes what it saw on a
lint error, a spent limit or a failed run; the acceptor checks each
answer; the tripwires, run by a sitting, check the system. What no
check looks for, such as a badly posed question, is left to a sitting
(`who-poses-and-who-judges-need.md`). Implementation needs no party of
its own: the first system was built by three handoff units in about 35
minutes. Design is a sitting, convened when a pass shows a gap.

A headless run launches as a named agent definition and reports its billed
tokens and cost (`measure2/driver-script.md`, "What was tested first").

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: headless
> managers drove both trial rounds with tools. Each launch on Sonnet
> cost $0.21 or $0.27, and the one on Haiku $0.0145
> (`measure2/process-trials.kb/what-the-failures-share.md`, "What the
> window cost"). The Haiku manager handled its one stop as briefed
> (`measure2/process-trials.kb/2026-12-13-004-round-2-haiku.md`, Stops).
> The Sonnet managers handled theirs as briefed except that they lost
> two stop lines to a pipe and a `$(...)` capture, and read their own
> files under `trash/` against the brief
> (`measure2/process-trials.kb/round-1.md`, section 2).

Closed by a pass driven by the script, or by the owner ruling that
driving needs judgment.
