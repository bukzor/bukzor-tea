---
label: REPLY_TYPE_ON_LEAF
standing: bare
verify: |
  (cd spikes/first-order-types && pnpm install --silent && pnpm exec tsc --noEmit) || exit
  grep -q '^export const bad: Cmd<string> = randomInt' spikes/first-order-types/src/registry/use.ts || exit
  (cd spikes/python-types && uv sync -q && uv run pyright)
---

# The reply type has to be stated where a leaf becomes a command

For `update` to know that a reply is a number, something in the
command's type must say so: a bare `{type: "random/int", min, max}` says
nothing about its reply. Two ways to carry it work in TypeScript, and
the first works in Python.

- A phantom on the leaf (the first-order spike's main design): the
  adapter declares `interface RandomInt extends Desc<number>`, and the
  constructor lifts it to a command whose reply type is `number`. It is
  local to the adapter, needs no global declaration, and one type
  drives both what `update` sees and what the handler set requires.
- A registry (the same spike, `src/registry/`): each adapter adds its
  leaf's reply type to one shared interface by declaration merging, keyed
  by the `type` string. It works for what `update` sees: a wrong reply
  type is rejected, by a compiled expected error. The spike's registry commands carry only the
  message type, not a leaf set, so the handler-set check (T2) was not
  exercised through it. It is a global namespace and a second place to
  keep in step with the handler. What happens when two adapters pick one `type` was
  not tested by the spike; [the carrier decision][rtc] carries the
  argument.
- Python: `class RandomInt(CmdLeaf[int, "RandomInt"])` makes the leaf
  value itself the command, so its class carries the reply type. This
  is the phantom shape; there is no registry.

The Elm-style and constructor-tag spikes state the pair in the adapter's
constructor instead (`Cmd.of<Q, R>(req)`, giving a command whose type
holds the request and its reply), so the request object stays a plain
`{type, ...}`. That is a third spelling of the same thing: the reply type
is declared once by the adapter, at the point where a leaf is lifted, and
rides on the command's type. No separate descriptor concept is needed
beyond it, which reduces the plan's fourth hypothesis rather than
refuting it.

Evidence: [first-order answers][fo], [Python layout][py],
[constructor-tag surface][ct], [Elm-style type machinery][es].

[rtc]: ../decisions.kb/reply-type-carrier.md
[fo]: ../../../../spikes/first-order-types/README.md#answers-to-the-brief
[py]: ../../../../spikes/python-types/README.md#layout
[ct]: ../../../../spikes/constructor-tags/README.md#surface
[es]: ../../../../spikes/elm-style-types/README.md#type-machinery-t2-t3
