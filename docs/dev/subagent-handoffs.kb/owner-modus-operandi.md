# The owner's modus operandi with agents

> [!DRAFT] agent-authored 2026-12-02, vetoable. Nothing here is the owner's
> ruling: it is an agent's reading of how the owner acts.

The coordinator stands in for the owner when it directs other agents, so it
acts by these. They say when to step in, what to ask for, what counts as done,
what to rule and what to leave open, and how much authority an agent gets. The
channel is free to differ: chat for the owner; briefs, handoff files and a
postbox for the coordinator.

## What the owner does

Every item is the claim of the review sub-agent of 2026-12-02, read from that
day's sessions. Times are local (UTC-6). M is `8a5881f3` (`mvc-generalized`,
retired), K is `4de1e1c6` (the kernel session), B1 is `8066d08a` and B2 is
`b3052440` (the coordinator).

1. **Ask before directing.** Before choosing a direction, the owner asks the
   agent that will do the work what it thinks, and carries one agent's review to
   another to be answered. About a quarter of the day's messages are such
   questions. (M 12:31, 14:20, 14:22, 14:24 to 14:30; K 14:18, 14:25, 14:29; B1
   14:06, 14:48, 14:53.)
2. **An agent's recommendation stands.** It holds on its merit until vetoed, and
   is not parked as something the owner must rule. The owner is asked only where
   a choice blocks work or is costly to undo. (M 14:31, 14:32; K 15:22.)
   The owner, to `python-rationalize` on 2026-12-07: "vetos are not, by
   default, items 'waiting for you'." A choice is reported, and nothing is
   queued for the owner but what they want or meant.
3. **The owner rules goals and meanings, and little else.** Rulings today were
   about what the owner wants, what the owner's own words meant, and thresholds
   of policy. Design choices were left to agents. (K 12:25; M 13:20, 13:49,
   13:53; B1 14:06, 14:11, 15:12.)
4. **Authority widens with evidence.** An agent starts with room to overreach,
   on the understanding that overreach is discussed afterwards, and gets more as
   its process earns it. When the cause of a problem lies outside an agent's
   scope, the scope is widened to reach it. (M 10:38, 13:36, 14:43; K 12:28,
   12:51, 13:15, 13:29; B1 14:14, 14:53.)
5. **An instruction is guidance, and an example is not a scope.** Work is judged
   against what was asked and why, not against the letter. The owner's standing
   instructions say the same of briefs: an agent may deviate from one with a
   stated reason. (M 13:22, 13:23; K 12:21.)
6. **Step in when the work outgrows the request.** The owner cut in within
   minutes of an agent building more than was asked. The remedy was to cut back
   to what can be reviewed and set the excess aside on a branch, not to discard
   it. Large work is reached by small steps. (K 12:35, 12:36, 13:15, 13:29.)
7. **Review asks what can go.** The commonest correction of the day: remove
   incidental structure, shorten an overgrown step, take the simpler of two
   forms, drop a record of a state that no longer matters. (M 12:48, 13:24; K
   12:56, 13:47.)
8. **Names are chosen on merit and mean one thing.** A name is picked so that a
   search for it finds only its idea; the better name beats the older one; a
   word with a reserved meaning is not reused. (M 10:44, 12:32, 14:40, 14:42; B1
   14:11, 14:14.)
9. **A repeated error is fixed at its cause.** A fact that keeps going stale
   gets one home and one keeper. A behaviour that recurs is traced to the text
   that teaches it, and that text is amended. (M 14:26, 14:32; K 13:04, 13:06.)
10. **Done means reviewed, committed, pushed and recorded.** The owner reads a
    diff, or lets a coordinator accept at high confidence, scaled by what a
    wrong acceptance would cost. Commits go to the remote. The session's work is
    written where the next session finds it. (M 10:38, 13:12, 13:21, 13:34,
    14:45; K 13:04, 14:18; B1 15:07.)
11. **The supervising agent's attention is spent last.** Delegate, run units in
    parallel when they do not touch, and send a follow-on message to an agent
    that still holds the context when that is cheaper than a new unit. (K 12:50,
    12:51, 12:56; M 12:37, 14:42.)
12. **Two passes over one thing get differing roles.** A second agent that
    reads the same sources the same way agrees with the first out of shared
    bias. The owner, to the coordinator on 2026-12-07, of a formalization run
    twice, blind: "to avoid self-agreement, give them two usefully-differing
    roles, such that agreement is more likely to be due to truth than bias".
    (The coordinator's reading, 2026-12-07.) Tried the same day on the
    Python's `Par` and `Run`: a cold reader and the kernel session each found
    a fault the other did not, and both found the law sound. The reader was
    not told the builder's suspects until its own findings were committed.
13. **What an agent does by default is not told to it.** An agent changes its
    own paths on its own judgment, and a peer's note or pointer is input to
    that judgment. The owner, to the coordinator on 2026-12-08, of a message
    telling `python-rationalize` to land a peer's note in its own form and on
    its own judgment of the wording: "this is default behavior. mandating it
    is counterproductive." So a message to an agent carries the pointer and
    what the receiver cannot find out, and nothing its license already has it
    do. (The coordinator's reading, 2026-12-08: an instruction that restates
    the default puts the sender's judgment where the receiver's belongs.)
    Nor does it carry what is not the receiver's to hold. The owner,
    2026-12-10, of a message telling `design-scorer` the Fable quota was
    nearly spent and to argue for Fable in its requests: "that's neither
    appropriate nor desirable :( the purpose of different agents is to hold
    different contexts, without pollution or dilution." So a constraint the
    coordinator meets, such as quota or which model runs a unit, is met in
    what the coordinator launches, and the agent never hears of it.

## How this is gathered

An agent that is not the coordinator reads what the owner typed to agents
working in this repo, from the session transcripts with
`Skill(claude-code-archeology)`, together with the standing instructions in the
owner's `~/.claude/CLAUDE.md`. Tool results, system reminders, expanded command
bodies and pasted text are left out.

- From each message, and what the agent had just done, it infers the rule that
  would have produced the message and predicts the next one. Several messages
  that one rule explains are one item.
- This repo is public. An item cites a session and a time and is stated in the
  reader's words. The owner's words, quoted, go in an untracked file under
  `/trash/`, which this file does not depend on.
- The reader signs the items as its own claims and commits nothing. The
  coordinator commits what it keeps.
