---
label: REPLY_TYPE_CARRIER
standing: open
why:
  - reply-routing.md
  - ../python-implementation.md
---

# Where does the type of a command's reply live?

For `update` to know that a reply is a number, and for `run` to require
a handler whose reply is a number, the reply type has to be recorded
where an adapter's leaf becomes a command. The spec's Addendum A.1 has
`Handler<C, R>` with `R` free, and says the pairing of a command with
its reply "depends on D1". The candidates differ in where the adapter
declares it:

- [Leaf phantom][leaf]: on the leaf's own type, as in
  `interface RandomInt extends Desc<number>`, so that lifting the leaf
  to a command gives a command whose reply is `number`.
- [Reply registry][reg]: in one shared interface that every adapter adds
  an entry to by declaration merging, keyed by the leaf's `type` string.

The decision waits on [reply routing][rr]. Under the Elm-style candidate
the two other TypeScript spikes stated the pair in the adapter's
constructor type (`Cmd.of<Q, R>`), where the reply is also the argument
type of the mapper; the question there narrows to how the handler set
learns it.

| | Leaf phantom | Reply registry |
|---|---|---|
| Where the reply type is declared | on the adapter's leaf type | in a shared interface, by merging |
| Global declarations | none | one interface for all adapters |
| A second place to keep in step with the handler | no | yes |
| A wrong reply type is rejected | yes | yes |
| Two adapters using one `type` string | not tested | a different reply type is a compile error (checked ad hoc, below); the same reply type merges without complaint |
| Python | the leaf's class carries it | no counterpart |

Both are certified to work in TypeScript by [the finding on where the
reply type lives][fnd]; the Python row is certified by the same finding
and by [the wrong-reply-type finding][pyv]. Only the leaf phantom is
built into the integrated cores, where it composes with the other
front-runners in both languages ([composition][comp]). It has two costs
there: a route whose payload is not the leaf's reply type is a
seven-line TypeScript error under a misleading hint
([error texts][errors]), and `run` must wrap its handler set in
`NoInfer` for inline handlers to infer their parameters
([inference][noinfer]).

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend the
> [leaf phantom][leaf]. It is the only carrier with a counterpart in
> Python, it needs no global declaration, and it keeps the reply type
> beside the handler's own types. The registry's one advantage, a plain
> request object, is also had by stating the pair in the constructor.

## Ruling

[leaf]: reply-type-carrier.kb/leaf-phantom.md
[reg]: reply-type-carrier.kb/reply-registry.md
[rr]: reply-routing.md
[fnd]: ../findings.kb/reply-type-on-leaf.md
[pyv]: ../findings.kb/python-reply-type-variance-hole.md
[comp]: ../findings.kb/front-runners-in-one-core.md
[errors]: ../findings.kb/integrated-typescript-error-texts.md
[noinfer]: ../findings.kb/typescript-inline-handler-inference.md
