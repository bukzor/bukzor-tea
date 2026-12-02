# The coordinator's policy of interaction

> [!DRAFT] agent-authored 2026-12-02, vetoable. Nothing here is the owner's
> ruling: it is agents' reading of how the owner acts.

The coordinator stands in for the owner when it directs other agents. What must
match is policy: when to step in, what to ask for, what counts as done, what to
rule and what to leave open, how much authority an agent gets. The mechanism
(chat for the owner; briefs, handoff files and a postbox for the coordinator) is
free to differ and is not this file's subject.

## Policy

Written by the review below. Each item is one thing the owner does when
directing an agent, stated so the coordinator can do the same through any
channel, with the sessions and times that show it.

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

## Where the coordinator departs from it

Written by the review below, and deleted item by item as each is closed. The
rule files now state policies 2, 4, 5, 6 and 10; what remains is conduct, which
only the next review can observe.

Every item is the claim of the review sub-agent of 2026-12-02.

1. **The kernel session still holds its recommendations for the owner** (policy
   2). It was told to treat a brief as the owner's instruction, and it listed a
   basis choice and four draft decisions as awaiting the owner when none blocked
   it (K 15:19). To close: tell it that its recommendations stand and that a
   brief is a best guess, in the same message that asks for its review.
2. **The coordinator has directed the kernel session without asking it**
   (policy 1). To close: the review of `/spec/` that the plan's wave 1 now
   names.
3. **Its review is untested** (policies 6 and 7). No unit had been received.
   The method reads a report, a diff and rerun checks, and looks only when a
   unit ends; the owner's commonest correction was to ask what could go, often
   prompted by an agent's side remark. To close: at each Receive, read the diff
   for sense and for what can be cut, and send back what cannot be reviewed.

## How it is reviewed

An agent that is not the coordinator runs this, on request or after a wave.

- The reference is what the owner typed to agents working in this repo, read
  from the session transcripts with `Skill(claude-code-archeology)`, together
  with the standing instructions in the owner's `~/.claude/CLAUDE.md`. Leave out
  tool results, system reminders, expanded command bodies and pasted text.
- From each of the owner's messages, and what the agent had just done, infer the
  policy behind it. A policy is a rule that would have produced the message, and
  it predicts the next one. Several messages that one rule explains are one
  item.
- Read the coordinator's policy the same way: from what it did in its own
  transcripts and what its briefs, plans and rule files tell agents, never from
  its account of itself.
- Compare policy with policy. For each moment the owner corrected or redirected
  an agent, say whether the coordinator, holding its own policy, would have made
  the same call at about the same point. Then the reverse: what the coordinator
  asks of agents that the owner would not.
- A difference that changes only the channel is no finding.
- This repo is public. This file cites a session and a time and states the
  policy in the reviewer's words. The owner's words, quoted, go in an untracked
  evidence file under `/trash/`, which this file does not depend on.
- The reviewer writes the two sections above and nothing else that is tracked,
  signs each item as its own claim, and commits nothing. The coordinator commits
  what it keeps.
