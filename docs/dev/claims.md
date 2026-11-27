---
label: TEA_RECORD
standing: agent
ontology:
  - drain
  - leaf
  - route
  - first-order
  - Elm-style
  - constructor tag
  - finding
  - decision
  - candidate
  - front-runner
  - spec amendment
non-claim-tokens:
  - F1
  - F2
  - F3
  - F4
  - F5
  - F6
  - F7
  - F8
  - F9
  - F10
  - F11
  - F12
  - T1
  - T2
  - T3
  - Q1
  - Q2
  - Q3
  - P1
  - P2
  - P3
  - P4
  - P5
  - P6
  - D1
  - D2
  - D3
  - D4
  - D5
  - B023
  - NONE
  - COUNTER
  - PY
  - CL
  - SL
  - TS7006
  - DRAFT
  - README
  - SPEC
  - CLAUDE
  - JSON
  - GPU
  - DOM
  - API
  - IDB
  - TDZ
  - NPM
  - URL
stale-when: >-
  SPEC.md's Decisions section is rewritten, or a new spike lands under
  spikes/ -- either can move evidence this ledger summarizes.
---

# What the spikes established about the spec, and what is left to rule

This ledger holds what the design-space spikes found about the spec, in
the form the user rules on: facts with the commands that reproduce them,
the decisions those facts bear on, and the edits to `SPEC.md` that need
no decision.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the ledger's shape and
> its vocabulary.

[The spec][spec] is the design. The ledger has three theories, each of
which rests on the one before it:

- [findings] are facts, each certified by a command that reproduces it.
  They are the only claims here that need no judge.
- [decisions] are the questions with two or more contending answers. Each
  one is open until the user rules on it, and its front-runner, if it has
  one, is an agent recommendation that the user can veto.
- [spec-amendments] are single proposed edits to the text of `SPEC.md`
  that need no decision first: a sentence that is false, or one that is
  true only of JavaScript.

The spike READMEs and their code stay where they are, as the witnesses.
A claim here states its point in a few sentences and links to the README
section that proves it. A claim never copies a README.

A user input that bears on more than one decision, such as the
[parallel Python implementation][python], is a claim directly in
`claims.kb/`, quoted in the user's words.

## Vocabulary

These words are used across the ledger in the following senses. None of
them is the spec's own, and a reader who knows the spec but not the
spikes needs them.

- **drain**: one run of the loop. It takes messages off the queue one at
  a time until the queue is empty, then reconciles subscriptions and calls
  `render`. A `dispatch` from outside a drain starts one. A `dispatch` from
  inside a drain (a handler or source replying synchronously) only
  enqueues.
- **leaf**: the description an adapter defines for one command or
  subscription, such as `{type: "random/int", min, max}`, before any
  program has routed it.
- **route**: what a parent adds to a child's command or subscription so
  that the reply comes back as the right message. A route is a function
  under Elm-style and data under the other two designs.
- **Elm-style**: the branch of the spec's D1 in which a command holds a
  function that turns its reply into a message.
- **first-order**: the branch of D1 in which a command holds only data,
  and the route is a string tag, such as `tag("Step", cmd)` or
  `wrap({type, id}, cmd)`.
- **constructor tag**: the hybrid the spikes found. The route is a
  message constructor the core makes. The type checker sees a function,
  and the runtime stores only its data template.
- **finding**, **decision**, **candidate**, **front-runner** and **spec
  amendment** are defined where their files live, in [findings],
  [decisions] and [spec-amendments]. They are stipulated here because
  every theory uses them.

## Scans

```sh
grep -rl 'standing: open' docs/dev/claims.kb/decisions.kb/    # decisions awaiting a ruling
grep -rl 'standing: agent' docs/dev/claims.kb/                # recommendations open to veto
grep -rl 'verdict:' docs/dev/claims.kb/                       # options ruled out
llm-claims-kb-flatten docs/dev/claims.kb                      # the whole ledger as one text
```

[spec]: SPEC.md
[findings]: claims.kb/findings.md
[decisions]: claims.kb/decisions.md
[spec-amendments]: claims.kb/spec-amendments.md
[python]: claims.kb/python-implementation.md
