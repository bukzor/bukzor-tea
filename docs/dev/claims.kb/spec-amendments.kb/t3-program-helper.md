---
label: T3_PROGRAM_HELPER
standing: agent
why:
  - ../findings.kb/standalone-update-inference.md
---

# T3 promises inference that TypeScript gives only through a helper

T3 should say that in TypeScript the core exports an identity helper,
`program(...)`, through which `update` is written to infer.

> [!DRAFT] agent-authored 2026-11-27, vetoable

T3 now reads:

> **T3. Inference first.** No `any` in the public API. User code rarely
> needs annotations beyond the model and message types.

A standalone `update` function infers an array, not a pair, and in the
first-order design it also loses the set of leaf commands it emits, so
`run` cannot require the handlers. Written inside a `program(...)` call,
the same function infers exactly, with no annotation beyond the model and
message types ([finding][f]). This holds in all three TypeScript designs,
since the cause is how TypeScript types a returned `[model, cmd]` literal,
not how a route is represented. So T3 as written is true only for code that
goes through a helper the spec never mentions. Python has no such need: a
returned tuple is a tuple.

Proposed addition to T3:

> In TypeScript the core exports `program(...)`, an identity function
> that gives `update` its expected pair type; an `update` written outside
> it may need its return type annotated.

The other amendments to T3 (naming the checker, in the Python rewording)
change different sentences and stand apart from this one.

[f]: ../findings.kb/standalone-update-inference.md
