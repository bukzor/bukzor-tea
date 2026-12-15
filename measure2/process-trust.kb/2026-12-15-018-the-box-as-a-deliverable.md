# Unit 018: the box, as a deliverable the owner can try

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`. Other agents are working here at once: add files, change
only what this brief names, commit by explicit path, push.

## Why

The owner, 2026-12-15: "i'd like to see a cut of 'deliverables' such that
you can deliver and i can "kick the tires on" parts of the system while
the rest is in flux". The box (`bin/boxed`) is the first: it needs
nothing else in the system and no model. You are in charge of it as a
deliverable. This is quality assurance of the owner's own tool on the
owner's own machine.

## What to make

1. `deliverables/box.md`, the try-it page. A reader with no context can,
   in five minutes: open a shell in the box on a demo directory; see what
   is readable, what is writable, what the environment lends
   (`BOXED_COPY`, `BOXED_GIT`, `BOXED_RUN`, `BOXED_TRANSCRIPTS`); see what
   is refused. State the box's view as a short table: each row a path or
   capability, and whether the box grants it. Take the table from
   `bin/boxed` itself and from the ledger claim
   `problem-solving-process.kb/design.kb/architecture.kb/what-a-run-can-see/its-view-and-nothing-else.md`;
   where they disagree, say so in your report and do not paper over it.
   Plain words, short. Every command on the page is one you ran.
2. `deliverables/box/probe`, one script with no model in it, run as
   `bin/boxed TREE WRITABLE -- deliverables/box/probe` (or however it must
   be reached from inside). It prints one line per row of the table:
   granted or refused, as observed from inside. It only observes: it
   lists, stats, tries to create a file and removes it. It reads no
   credential file's contents (existence and readability only; never
   print, copy or commit contents), and makes no network request beyond
   one connection attempt to show whether the network is open.
3. A test, `packages/ratchet/tests/test_box_view.py`, that runs the probe
   in the box on a temporary tree and compares its lines to the table.
   Skipped with a clear reason where `bwrap` is absent. Where the box
   grants something the ledger claim says it should not, mark that row an
   expected failure and name it in your report; do not change `bin/boxed`.

## Bounds

- No model calls; $0.
- Do not read under `measure/`.
- Do not change `bin/boxed`, `drive.py`, or any existing test.
- `uv run pytest packages` passes before you commit, with the same
  counts as before plus yours.

## Report

Append below: the table as observed; rows where the box, the page and
the ledger disagree; what the owner should try first; anything that
would make the box easier to trust.
