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

Held meanwhile: a session drives by hand, following
`measure2/.claude/must-read.kb/when/driving-the-questions-tree.md`.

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
lint error, a fired tripwire, a spent limit or a failed run; the
acceptor checks each answer; the tripwires check the system. What no
check looks for, such as a badly posed question, is left to a sitting
(`who-poses-and-who-judges-need.md`). Implementation needs no party of
its own: the first system was built by three handoff units in about 35
minutes. Design is a sitting, convened when a pass shows a gap.

A headless run launches as a named agent definition and reports its billed
tokens and cost (`measure2/driver-script.md`, "What was tested first").
Not yet tested: a headless run that uses tools.

Closed by a pass driven by the script, or by the owner ruling that
driving needs judgment.
