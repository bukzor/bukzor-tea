# Plans the coordinator runs through other agents

One plan per item: `<plan>.md` states the goal, the route and the waves, and
`<plan>.kb/` holds one handoff file per unit of work, in the form of
`Skill(subagent-handoffs)`. Belongs here: work the coordinator hands to another
agent. Does not belong: design (`../claims.kb/generalized-mvc.md`), or a plan an
agent runs inside its own directory with its own sub-agents.

`owner-modus-operandi.md` is the one file here that is no plan: how the owner
directs agents, which the coordinator follows when it directs them.

## Postbox: how a live session is woken

A sub-agent is launched with its handoff file's path. A session that is already
running cannot be launched, so it is woken by a file landing in its postbox.

- Each session's postbox is `.claude/postbox/from/<sender>/`, under the
  directory that session writes: the repo root for the coordinator,
  `docs/dev/mealy-kernel/` for the kernel session. Postboxes are
  untracked.
- A message is a file named after a handoff file here. It holds one line: `do`,
  `reread`, `resume` or `done`, then that handoff file's path. The sender writes
  it somewhere else and `mv`s it in, so it arrives whole.
- The handoff file is the record, and a message only wakes. Delete a message
  when the work it names is finished. After every wake, and before going idle,
  act on each message still in your postbox.
- An agent answers with `done` and the handoff file's path, in the coordinator's
  postbox, once the file says `status: done` or an Open Question in it blocks
  the unit.
- A note that carries its own content is no wake message: it is committed the
  day it is written, in a tracked home, and a wake message points at it. The
  coordinator's postbox is ignored by git, so nothing lasting is left in it;
  the Python plan keeps its peers' notes under `python/.claude/postbox/from/`.
  ([!DRAFT] agent-authored 2026-12-07 by the coordinator, vetoable.)
- To wait, run this in the background, act when it exits, and run it again:

      mkdir -p POSTBOX && inotifywait -qq -e moved_to -e close_write POSTBOX
