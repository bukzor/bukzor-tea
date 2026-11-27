---
label: EFFECT_TEA_T2
standing: bare
verify: |
  et() { gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/$1?ref=df46d6a4134b24ff452c9c9b112654a676a9c729"; }
  et src/program.ts | grep -c 'export type WithRunCommand<Command, Message, R> = \[Command\] extends \[never\] ? object' &&
  et src/program.ts | grep -c 'readonly runCommand: RunCommand<Command, Message, R>' &&
  et src/command.ts | grep -c 'export type RunCommand<Command, Message, R = never> = (command: Command) => Execution<Message, R>' &&
  ! et src/program.ts | grep -c 'Handlers<'
---

# effect-tea checks "has a `runCommand`" per program, not a combined handler set

effect-tea's rule for interpreters is: a program whose command type is
not `never` must have a `runCommand` function that turns each command
into an effect. That is checked for each program on its own. There is no
mapped type over the leaf commands and no registry of handlers at the
edge.

This is simpler per program and weaker than this spec's T2:

- Whether `runCommand` handles every command is the user's own `switch`
  inside it, so exhaustiveness is not checked across adapters.
- Adapters from several packages combine as Effect services, not as a
  handler set built by spreading objects together, so the spec's F10
  ("the check applies to the combined set") has no counterpart.

The spec's `Handlers<L>` mapped type is shorter and checks the combined
set directly; the spike's advice is to keep it. The check reads the
pinned source: the type that demands `runCommand` only when the program
has commands, the shape of `RunCommand`, and the absence of a handler-set
type in `program.ts`. Whether a missing service is a readable error at
`start` was not tested; nothing of effect-tea was installed or run.

Evidence: [declared-routing, required interpreters][dr].

[dr]: ../../../../spikes/declared-routing/README.md#how-effect-tea-works
