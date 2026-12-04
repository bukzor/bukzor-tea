# A semantic layer beneath the syntax

> [!DRAFT] agent-authored 2026-12-02, vetoable. It answers requests from the
> generalized-MVC effort (`../claims.kb/generalized-mvc.md`, TEA_BASIS), relayed
> by the user.

## Why

The kernel's theory (trace equivalence, bisimulation, congruence, the laws) is
stated on terms, but uses only three things of a term: its state type, its
initial state and its step function. Finiteness is used by `Fn.ofFun`,
`normalize`, `decEq`, the cost model and the passes, and nowhere else.

So the theory moves down onto a plain record of those three things over
arbitrary types, and the term-level theorems become corollaries. `Ty`, `Fn`,
`decEq` and the passes do not change. Machines over unbounded host types, which
the generalized-MVC design needs, then share one definition of equivalence with
the kernel, and its ports, interleaving and runtime rules can be sibling
libraries over the record (as D-011 prescribes for nondeterminism).

## Names

The record is the Mealy machine, so it takes the name `Machine`. The syntax,
which `CLAUDE.md`'s vocabulary already calls a term and whose module is
`Mealy/Term.lean`, becomes `Term`.

## Route

In sequence; every commit leaves `lake build` and `lake test` passing.

- [x] [rename the syntax `Machine` to `Term`](semantic-layer.kb/2026-12-02-001-rename-term.md)
- [x] [the record, its equivalence, and denotation](semantic-layer.kb/2026-12-02-002-record.md)
- [x] [composition and congruence on the record](semantic-layer.kb/2026-12-02-003-composition.md)
- [x] [the laws on the record](semantic-layer.kb/2026-12-02-004-laws.md)
- [x] [timing-tolerant equivalence (O-001)](semantic-layer.kb/2026-12-02-005-timing.md)
- [x] [JSON trace exporter](semantic-layer.kb/2026-12-02-006-trace-export.md)
- [x] [sweep what the layer left stale](semantic-layer.kb/2026-12-02-007-sweep.md)

Not in this plan:

- Ports (edge and level), interleaved groups, runtime rules: the generalized-MVC
  sibling library's.
- A structural `stepFn` in place of the table: wanted only for generated code.

## Success criteria

- `lake build` and `lake test` pass on the pinned toolchain, with no `sorry`.
- Trace equivalence has one definition, on the record; a term's `≈` unfolds to
  it.
- Every law of `Mealy/Laws.lean` has a record-level form from which the
  term-level one follows.
- `prettier --prose-wrap always --check` passes on every `.md` here.

## Record

Closed 2026-12-04; the owner accepted the layer as the formal basis. Commits
`57172b1..c87963f`; the handoff files are in `git log -- semantic-layer.kb/`
(under the directory's former name, `docs/dev/mealy-machine-discussion/`).
