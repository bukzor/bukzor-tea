---
label: REPLY_ROUTING
standing: open
why:
  - ../python-implementation.md
---

# How does a reply, or a child's message, get routed back to the right message?

This is the spec's D1, "How pure is 'data'?". A handler produces a reply
(a number, a key press) and a child program produces its own messages.
Something in the command must say which message of the parent's that
becomes, at every level of nesting. The candidates differ in what that
something is:

- [Elm-style mapper][elm]: a function, composed by `map`.
- [String tag][str]: data, a string such as `tag("Step", cmd)`, or a
  template such as `wrap({type: "Counter", id}, cmd)`.
- [Constructor tag][ctor]: a message constructor the core makes, which the
  types see as a function and the runtime stores as its data template.

The spec currently offers the first two. The third came out of the
spikes.

| | Elm-style mapper | String tag | Constructor tag |
|---|---|---|---|
| A command is plain data (clone, post, log) | no | yes | yes |
| Test equality with no naming discipline | no | yes | yes |
| TypeScript types | ~22 lines, not recursive | 128 lines, recursive | ~29 lines, not recursive |
| TypeScript error for a misspelt route | one line, where written | nine levels deep | one line, where written |
| Payload field of a routed message | any name | must be `value` | must be `value` |
| A route that computes (ok vs error) | yes | no, decided in `update` | no, decided in `update` |
| Python, under pyright strict | fits | needs two workarounds | fits; the tag is the class |

Rows 1 to 4 come from [command data][ctor-data],
[mapper equality][elm-eq], [type size][size] and [error texts][errors];
row 5 from [envelope][envelope]; the Python row from [pyright][pyright]
and [pickling][pickle].

The shape of a message the core dictates (the spec does not name one) is
the fifth row, not a separate decision: it follows from this one.

Decisions that wait on this one: subscription identity (D2), the
reply-type carrier, the core's reserved node names, and whether nodes
carry a required brand. The declared-children combinator is a separate
decision: it writes routes for the parent under any candidate here.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend the
> [constructor tag][ctor], in both languages. It is the only candidate
> that keeps every requirement the other two each keep: commands that are
> data, equality with no discipline, small non-recursive types, and
> errors on the line that is wrong. What it gives up, a route that
> computes, no acceptance program needed; such a reply is decided in
> `update`, as under the string tag. It also meets the spec's present
> wording ("no function appears in any ... command") literally, so the
> acceptance test needs no change.

## Ruling

[elm]: reply-routing.kb/elm-style-mapper.md
[str]: reply-routing.kb/string-tag.md
[ctor]: reply-routing.kb/constructor-tag.md
[ctor-data]: ../findings.kb/constructor-tag-command-data.md
[elm-eq]: ../findings.kb/elm-style-mapper-equality.md
[size]: ../findings.kb/routing-type-machinery-size.md
[errors]: ../findings.kb/routing-error-texts.md
[envelope]: ../findings.kb/constructor-tag-message-envelope.md
[pyright]: ../findings.kb/pyright-strict-typing.md
[pickle]: ../findings.kb/python-route-equality-and-pickling.md
