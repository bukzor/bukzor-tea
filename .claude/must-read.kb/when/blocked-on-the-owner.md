# When blocked on the owner

> [!@bukzor] 2026-12-12, to the coordinator: "please do `alert` me if someone
> is waiting on me. and/or teach them to do so".

An agent runs `alert "<what it needs, in one line>"` from its own pane when
it is blocked on the owner: nothing in its licence can go on until the owner
acts, as with a permission prompt or a question that has no default. It does
not alert for a finished run awaiting direction, or for a question in
`docs/dev/unruled.kb/` that states what silence does: it goes on by that
default ("vetoes are not 'waiting for you'"). Nor does it alert when the owner
has just written to it. The alert names its window and flags it in tmux's
status bar. ([!DRAFT] the coordinator's wording, vetoable.)
