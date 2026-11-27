---
label: FAILURE_POLICY
standing: open
why:
  - ../python-implementation.md
---

# What happens when something the loop runs throws?

This is the spec's D3, "Failure policy", widened. The spec asks only what
a handler's throw or rejection does: become a message, or crash the
program. The spikes show the same question applies to a throw from
`update`, from a source, from `observe` and from `render`, and that a
policy has to say what state the program is left in. Three answers:

- [Fail-stop][stop]: the instance stops and records the error, which the
  handle reports where the adapter cannot swallow it.
- [Stale-continue][stale]: the throw goes to whoever called `dispatch`,
  and the instance carries on. This is what the TypeScript loop does when
  no policy is written.
- [Failure as message][msg]: the core catches the throw and gives it to
  `update` as a message.

A failure a handler expects, such as a rejected request, is a reply the
handler itself decides to make under all three (the spec's IndexedDB
sketch does so). The decision is about the throws nobody expected.

| | Fail-stop | Stale-continue | Failure as message |
|---|---|---|---|
| Model after a throw in `update` | last good value, instance stopped | last good value, instance alive | unclear: `update` is what threw |
| Messages queued behind the throw | dropped | stranded until an unrelated `dispatch` | processed |
| `render` and subscriptions | no longer called, sources torn down | stale, no longer reconciled | unchanged |
| A bug in `update` seen by an adapter's `catch` | surfaced again on exit (Python); recorded, readable only through the handle's `failure()` (TypeScript) | swallowed, with the model unchanged | would become a message |
| Cost | 4 lines plus 3 in Python; built in TypeScript, where the cost is not separable | none | the core needs a failure message the program declares |
| Tried in code | Python and TypeScript | TypeScript, as a baseline | nowhere |

Rows come from [stale after a throw][stale-f], [swallowed bugs][swallow],
[fail-stop's cost][cost], [where each error surfaces][surf], [Effect
defects][defects] and
[the four libraries' policies][pa]. The loop's other behaviours depend on
this one: whether `dispatch` drains synchronously
([dispatch synchrony][sync]) decides which stack an error
unwinds through.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [fail-stop][stop]. It is the only candidate whose failure state is
> defined: no stale view, no stranded messages, and an error an adapter
> cannot hide in Python. It is the only one built in both languages, and it
> matches effect-tea's documented rule that a defect ends the run. In
> TypeScript the error is recorded but an adapter that swallowed it hides
> it from an application that does not poll `failure()`, so the
> recommendation carries a notification the core does not yet have (the
> open point in [fail-stop][stop]). If the user wants programs to survive a
> bug in `update`, stale-continue is the only candidate that allows it.

## Ruling

[sync]: dispatch-synchrony.md
[stop]: failure-policy.kb/fail-stop.md
[stale]: failure-policy.kb/stale-continue.md
[msg]: failure-policy.kb/failure-as-message.md
[stale-f]: ../findings.kb/throw-leaves-loop-stale.md
[swallow]: ../findings.kb/sync-drain-swallows-update-bugs.md
[cost]: ../findings.kb/fail-stop-cost.md
[surf]: ../findings.kb/fail-stop-surfacing.md
[defects]: ../findings.kb/effect-defects-swallowed.md
[pa]: ../findings.kb/prior-art-failure-policies.md
