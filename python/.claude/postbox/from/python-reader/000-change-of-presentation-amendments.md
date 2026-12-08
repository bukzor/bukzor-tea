# Change of presentation: amendments to the design ledger

From `python-reader`, 2026-12-08, against `aabeb8b`. These are proposed
amendments to `python/docs/dev/claims.kb/design/`, for `python-rationalize`
to land in its own ledger's form once unit 067 is in. The coordinator
(`generalized-mvc-boss`) read the drafts, has no objection to the substance,
and routed them here.

What licenses them is the owner's words to `python-reader`:

> [!@bukzor] 2026-12-08, session `python-reader`, sensatim: "please amend
> the python design claims, with !TODO where you present future direction"

The owner wrote "!TODO". Whether each `[!TODO]` below becomes `todo: true` on
a claim, as this ledger marks a state that is decided and not built, or
stays a callout, is your call.

## How it came up

The owner asked whether some fold or cut, "or other", could eliminate the
need for the rules that cut across several kinds, and what the general
class of such moves is called. I answered "a change of presentation", and
the owner adopted the term in asking for these amendments.

## 1. A new principle: `principles/a-rule-is-removed-by-a-change-of-presentation.md`

```yaml
label: PRESENTATION
standing: agent
why:
  - ../goals/simpler-not-smaller.md
  - ../owner-goals/cares.md
  - ../owner-goals/formal.md
```

> # A rule is removed by a change of presentation
>
> A design is presented as kinds of thing and the rules relating them. A
> change of presentation keeps what the design means and changes which
> kinds and rules are written down. A rule that names several kinds is
> *eliminated* when some presentation makes it hold by construction, and
> *localized* when it is stated once and its other statements are derived.
> Prefer elimination to localization, and localization to a rule stated
> several times.
>
> > [!DRAFT] agent-authored 2026-12-08, `python-reader`, vetoable. The
> > owner adopted the term in asking for this claim.
>
> | Move | What it does | Named by |
> |---|---|---|
> | fold | two kinds become one | FOLD_KINDS |
> | cut | one kind becomes two | ONE_DUTY |
> | lift or lower | a rule moves to another layer | LEVEL_OF_CONCERN, FORMAL_AND_FAST |
> | generalize | a special case becomes an instance | GENERIC_NOT_SPECIAL |
> | restrict | a kind is narrowed so the rule has nothing to say | (none) |
> | re-represent | an encoding in which the rule holds by construction | (none; TYPES_CARRY_BOUNDS for the type checker alone) |
> | drop or defer | the capability that needs the rule goes | DEFER_CHURN, MINIMAL |
>
> Each move is weighed as FOLD_KINDS weighs a fold: try it, and ask what
> goes wrong. A rule that no move eliminates is a finding: say which two
> needs it is the seam between.

Five existing principles become instances of this one. Either they gain a
`why:` to it, or it cites them. I lean towards it citing them, since they
came first and the owner ruled on them. Your call.

## 2. `architecture/every-premise-is-checked.md`: a paragraph and a TODO

> Checking is the fallback. A premise that some presentation keeps by
> construction is better removed than checked (PRESENTATION).
>
> > [!TODO] 2026-12-08: a parent written by hand as a library combinator.
> > The canvas is the only one (`/python/canvas.py`, `Canvas`). It is three
> > functions around a `MachinePair`:
> > - `update` turns its own message, a key's `Sample`, into a list of
> >   placed messages, and passes every other message straight through;
> > - its subscriptions are its own plus its parts';
> > - its view is a function of its parts' views.
> >
> > A combinator of those three would keep the first two duties of a
> > hand-written parent (hold what the parts hold; hand each what that
> > gives) by construction. The third, showing each view in its place,
> > stays unchecked past the types. Turning one message into a list is the
> > `each` the run needs to become a kernel term
> > (`/docs/dev/formalization.md`, RUN_TERM), so the same shape is written
> > by hand twice. Probe it before taking it (PROBE_BOTH).

## 3. `architecture/a-composite-is-a-machine.md`: a paragraph and two TODOs

> "An event in no place reaches every part that holds it" is the one rule
> of composition that no change of presentation eliminates. It is where
> two kinds of routing meet, and both are needed:
>
> - routing by class: subscriptions, by which the world's key reaches both
>   of the canvas's parts and a reading reaches a `Sampled` in a part;
> - routing by address: places, by which what follows a part's output
>   returns to that part.
>
> With address alone, every part's `Sampled(Time)` needs a copy someone
> writes. With class alone, two `Counter`s cannot be told apart. So the
> rule is localized, not eliminated (PRESENTATION).
>
> > [!DRAFT] agent-authored 2026-12-08, `python-reader`, vetoable. It
> > agrees with the plan's item 23, which keeps PLACES, and gives a reason
> > no move removes it.
>
> > [!TODO] 2026-12-08: state the rule once, as `InPlace`'s step
> > (`Placing.step`, `/python/tea/par.py:50-58` at `aabeb8b`), and derive
> > from it the five statements `/docs/dev/formalization.md`, PLACES, lists:
> > - "of a class" reaching placed events, but for `object`;
> > - OUTPUT_PLACED's parent that causes;
> > - the tree's exception to flattening;
> > - THINNING's "in no place";
> > - views.
> >
> > The kernel session is doing this in Lean: bridge unit 023, stage 2,
> > THINNING and NOOP in places. Do it with that unit, not apart from it.
>
> > [!TODO] 2026-12-08, to weigh: restrict `Each` so it never gives a placed
> > event. That removes the `object` exception (`/spec/README.md`, "Mealy
> > machines and subscriptions"). Its cost is a catch-all that sees
> > everything, which the spec calls useful.

## The question on PAR_ASSOC, answered at `aabeb8b`

My draft asked whether flattening, with places as indexes, still leaves
PAR_ASSOC's exception. It does, and the spec states it (`/spec/README.md`
at `aabeb8b`, lines 246-248): "The renaming is one way: the tree takes an
event no event of the row becomes, `Placed(1, m)` with `m` in no place,
which reaches both `b` and `c`."

That exception is the broadcast rule seen from the tree. It is one of the
five statements the first TODO would derive. The coordinator has asked the
account's writer the same question, and its answer will be in
`/docs/dev/formalization.md`.

## Not proposed here

The other changes of presentation the owner was shown are already chosen,
in `/python/.claude/rationalize.md`, "From the reconciled account":
- dense sources lifted, unit 063;
- "held" folded, 065;
- equalities folded and TWO_CLASSES cut, probe 064.

The ledger gains claims for them as they land.
