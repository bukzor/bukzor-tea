---
label: REPLY_ROUTING_CTOR_TAG
standing: agent
why:
  - ../../findings.kb/constructor-tag-command-data.md
  - ../../findings.kb/routing-type-machinery-size.md
  - ../../findings.kb/routing-error-texts.md
  - ../../findings.kb/constructor-tag-message-envelope.md
  - ../../findings.kb/python-constructor-positional-call.md
  - ../../findings.kb/front-runners-in-one-core.md
  - ../../findings.kb/pyright-strict-typing.md
  - ../../findings.kb/python-route-equality-and-pickling.md
---

# The route is a message constructor the core makes

A route is a message constructor. To the type checker it is a function
from the reply to the message. To the runtime it is only its data
template, which is what the command stores. `map` accepts only a
constructor the core made, so no user function can enter a command.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

In TypeScript, the user declares the message union as usual and makes
one constructor per routed variant:
`const Step = variant<Msg>()({type: "Step"})`, then
`Cmd.map(Step, randomInt(1, 10))`. A keyed child is a constructor with an
id in its template. In Python the constructor is the message class
itself: `into(Stepped, cmd)`, and the class is the `match` pattern.

What it keeps:

- A command tree is plain data: `structuredClone` and deep equality hold,
  even for constructors made inline ([command data][data]).
- The types are Elm-style's in size and shape: about 29 lines, not
  recursive, exact inference through nesting ([type size][size]).
- Errors are as readable as Elm-style's, and a misspelt route is one
  line where it is written ([errors][errors]).
- In Python under pyright strict, T1 to T3 hold with no workarounds
  ([pyright][pyright]), for a program whose every message is routed.
- It composes with every other front-runner in both languages
  ([composition][comp]); the TypeScript constructor is the same
  `variant`, `Ctor` and `{$: "map", into, of}` as in the constructor-tag
  spike, unchanged.

What it costs:

- In TypeScript a routed message carries its payload in `value`
  ([envelope][env]). In Python the class is called positionally, so the
  payload field has any name ([positional][pos]).
- A route cannot compute. A reply that should become one of several
  messages is routed in raw and decided in `update`.
- A constructor is a function, so it must not be stored in a model or a
  message.
- In Python, pyright accepts a lambda as a constructor; only a runtime
  check rejects it. A class-only protocol rejects lambdas in both
  checkers, but under pyright it loses the message type.
- In Python, a class reference is data only to pickle. Serializing to JSON
  or to a TypeScript peer needs a registry from names to classes
  ([pickling][pickle]).

What it would change in `SPEC.md` if chosen:

- D1: add this as the chosen branch: "A command carries only data. The
  only mapper is a message constructor made by the core, which is a
  function to the type checker and its tag template to the runtime."
- F6: "`map`, `batch` and `none`, where `map` takes a message
  constructor."
- F2: add "In TypeScript, a variant used to route replies or child
  messages carries its payload in `value`."
- F3 and the acceptance test's "no function appears in any ... command"
  stay as they are.

[data]: ../../findings.kb/constructor-tag-command-data.md
[size]: ../../findings.kb/routing-type-machinery-size.md
[errors]: ../../findings.kb/routing-error-texts.md
[pyright]: ../../findings.kb/pyright-strict-typing.md
[env]: ../../findings.kb/constructor-tag-message-envelope.md
[pos]: ../../findings.kb/python-constructor-positional-call.md
[comp]: ../../findings.kb/front-runners-in-one-core.md
[pickle]: ../../findings.kb/python-route-equality-and-pickling.md
