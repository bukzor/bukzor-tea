# unruled.kb -- what waits for the owner

> [!DRAFT] agent-authored 2026-12-02 by the coordinator, vetoable.

One file per thing the owner has been asked and has not answered. A file says
what to open, which session to talk it through with, what happens if the owner
says nothing, and where the answer will be recorded. It points at the thing under review and never copies it.

- The owner answers in the file, in their own words, or in chat. Either way the
  coordinator records the answer in its home (the ledger, the spec, a rule file)
  and deletes the file. An empty directory means nothing is waiting.
- Add a file when a question is the owner's alone: what they want or meant, or a
  choice that is costly to undo. A recommendation an agent can act on is acted
  on and reported, and gets no file.
- Number files in the order the owner should read them.
- Not here: work for agents (the plans in `../subagent-handoffs.kb/`), or
  anything already answered.
