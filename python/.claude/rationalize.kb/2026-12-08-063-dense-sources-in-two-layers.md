---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "From the reconciled account"; "The owner's rulings" on time, dense sources, two layers, Read; "Vetoable, not waiting", items 1, 8
  - docs/dev/formalization.md # OWNER's ONE_LAYER and KINDS_DIFFER; NOT_SIMPLE's DENSE and FAILURE; LAWS' THINNING, FILTER, HOLD_SOUND; UNDETERMINED's U_UNHELD, U_FAILED; WORLD's PUMP; read only
  - python/docs/dev/claims.kb/design/principles/a-formal-layer-and-a-fast-layer.md
  - python/docs/dev/claims.kb/design/principles/failure-is-loud.md
  - python/docs/dev/claims.kb/design/architecture/a-dense-source-is-sampled.md
  - python/docs/dev/claims.kb/design/architecture/the-fast-layer-is-proven-equal.md
  - python/docs/dev/claims.kb/design/architecture/each-gives-no-placed-event.md
  - python/tea/core/sampling.py
  - python/tea/host/ # hosting.py, pump.py
  - spec/README.md # dense sources (about lines 45-55), `Hold` ("and no others"), "The host"
---

# Dense sources, stated in two layers

**Parent:** [the plan](../rationalize.md) (sixty-third)

## Problem Statement

The spec states one layer: what a host reads defines what `Each` of a dense
source is given. The owner asked for two, and said the definition is not
the host's:

> [!@bukzor] 2026-12-06: "a very formal layer and a less-formal but fast
> layer, with a (ideally, proven) equivalence relation between them"

> [!@bukzor] 2026-12-06, of the pump serving `Sampled` directly: "To the
> extent that it matches the formalized (or, formalizable) definition, yes.
> But only to that extent."

> [!@bukzor] 2026-12-07, of whether an `Each` of a dense source means
> anything: "Yes. Why wouldn't it? ... It does have a meaning, just it may
> be infeasible to use."

The reconciled account draws the consequence (ONE_LAYER, DENSE,
HOLD_SOUND), and this unit takes it:

- **The definition.** A source is the stream of all its events, dense or
  not. `Each(D)` is given every one; `Sampled(D, at=X)` the latest at each
  event of `X`.
- **The implementation.** A host may leave out any event that no held
  subscription can tell was left out. Reading each dense source just
  before every event is one such host. Nothing in the definition mentions
  reading.
- **What a host cannot serve it refuses.** A subscription that can tell
  (the account's "not feasible": `Each(D)` of a dense `D`) is refused as
  it is held, naming the subscription and the source, on a host that
  leaves that source's events out. Today it is silently given whatever the
  host happened to read, which turns on events nobody holds.

Land it in the spec and the Python:

1. The spec's sentences on dense sources, `Hold` and the host, rewritten
   to the two layers. `Hold`'s "and no others" against the host's "drops
   nothing at arrival" (U_UNHELD) is settled by the same rule: say which
   events a host may leave out, once.
2. The refusal, in `tea/host/`. Find the plainest way a host knows that a
   subscription can tell: a property the subscription states of itself is
   one candidate; a list in the host is not, since a host knows no
   program's subscriptions. It must see through `InPlace`. Decide what
   `Each(object)`, the catch-all, is on such a host, and say why
   (`each-gives-no-placed-event.md` is the neighbouring open question; do
   not settle that one here). A test for each refusal, and for a host with
   no dense source, which refuses nothing.
3. Three sentences the account found missing, each stated once in the
   spec: the count of module kinds derived, not asserted (KINDS_DIFFER:
   one kind, and one property, giving before it returns, which `Read`
   alone needs); that a drain need not end (PUMP); and that past failing
   for good a binding's behaviour is its own (U_FAILED), the three kinds
   of error staying as the owner ruled them.
4. The statement the Lean is owed
   (`the-fast-layer-is-proven-equal.md`): one sentence of the spec, small
   enough to prove, that reading before every event gives a feasible
   subscription what the stream of every event would.

Then the docs that state the old form (`python/README.md`, the plan's
acceptance criteria, the ledger claim `a-dense-source-is-sampled.md`,
keeping its label and `why:`), the traces regenerated with lines changed
by file, and an item on
`python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`.

Report each spec sentence changed, old beside new; what the host's code
gained; and whether any existing example or test relied on `Each` of a
dense source. If one of the examples under `python/` does, stop before
changing it and report.

The TypeScript port starts from the commit before this one and reaches its
host about an hour in; keep the change to `tea/core/` nil or tiny, and say
exactly what it was.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` (but the one claim named) and `.claude/rationalize.md`'s
sections other than "Acceptance criteria"; `spec/**`.

## Steps

Read at `7876410` (python plan: 065 received).

- [x] The refusal: tests first (red), then `Subscription.samples` and the
      host's check.
- [x] The two tests that held `Each(Time)` on a reading host, mended.
- [x] The spec; `python/README.md`, the criteria, the claim, the todo item.

## Decisions

- How a subscription can tell: it states `samples`, the sources whose
  events it would give the same of if given only the latest before each
  other event. Default none, so an author's own is refused unless it says
  so (loud, not silent). `InPlace` delegates. Not "counts" (its
  complement): `Each` then needs no override.
- Which sources are dense: each class the host has read. It reads before
  `Started`, so before the first output is performed.
- Where: each output's subscriptions, through a third function of the
  pump's, `refuse_unserved`. Not at `Hold`: `Each(Time)` beside
  `Sampled(Time, at=Poke)` changes no source held, so no `Hold` comes.
- `Each(object)` is refused on such a host: it is given every event, the
  dense source's too, which is what the definition gives and no host can.
  EACH_UNPLACED untouched.

## Open Questions

- A class first read late is dense only then: refused at the next output.

## Final report

Checks: basedpyright 0, ruff clean, format clean, 145 passed (was 139),
layering unchanged. Traces regenerate unchanged; the wire is unchanged.
No example relied on `Each` of a dense source; two host tests did
(`hosting_test` reader-raises, `pump_test` reading-before-every-event),
now witnessed by a monitor of the run.

`tea/core/`: `Subscription.samples` (default `()`), `Sampled.samples =
(source,)`, `InPlace.samples` delegating: 19 lines. And `Hold`'s
docstring ("and no others" gone).

The host gained `dense`, filled by `read`, and `refuse_unserved`; the
pump a third host function, called before `Changes` per output.

Spec, old / new:
- Dense sources: "Its host gives some ... An `Each` of a dense source
  gives the program each reading its host gives" / the stream of all
  events is the definition; a host may leave out what no subscription held
  at its turn could tell, and no other; reading is one use; `Each(Time)`
  refused.
- `Hold`: "and no others" / "the others may stop, as no subscription held
  could tell".
- Host: "drops nothing at arrival, as the pump judges each event at its
  turn" / "... as what it may leave out is judged at an event's turn".
- "Its modules are of one kind" / the count derived: one kind, one
  property, which `Read` alone needs.
- New: `samples`; the refusal paragraph; `Each(object)` refused; rule 2
  "a drain need not end"; U_FAILED; owed item 7, the Lean's statement.

Owed: `the-fast-layer-is-proven-equal.md` (outside scope) still says the
Python owes a statement; it is spec item 7.
