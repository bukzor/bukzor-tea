---
label: TAG_CHILD_ID
standing: bare
verify: |
  (cd spikes/first-order-types && pnpm install && pnpm exec tsc --noEmit &&
    node --input-type=module -e '
      import assert from "node:assert/strict";
      import { cmd, tag, wrap } from "./src/tea.ts";
      const leaf = cmd({ type: "random/int", min: 1, max: 6 });
      assert.deepEqual(tag("Counter", leaf).into, { type: "Counter" });
      assert.deepEqual(wrap({ type: "Counter", id: 7 }, leaf).into, { type: "Counter", id: 7 });
    ') || exit
  (cd spikes/constructor-tags && pnpm install && pnpm test)
---

# A tag that carries only a name cannot route to one child of a list

Routing a reply with `tag(name, cmd)` produces the message
`{type: name, value: reply}`, and nothing else can be put in it. For a
list of child programs that is not enough: the parent cannot tell which
child the reply is for. `wrap({type: "Counter", id}, cmd)` stores the
whole template, so the message is `{type: "Counter", id, value: reply}`.
`tag(name, cmd)` is the case of `wrap` with a template that holds only
the name.

- The first-order spike's keyed list of counters is written with `wrap`
  and compiles; the check above shows the stored routes: `tag` keeps
  `{type}` only, `wrap` keeps the id as well.
- The constructor-tag spike reaches the same place from the other side:
  a constructor made with an id in its template, such as
  `CounterAt(1)`, stores `{type: "Counter", id: 1}`, which is data, and
  its test checks that two ids give two different routes.

So the data-route designs need the template form, with or without a
function-looking spelling. `tag` alone is a shorthand, not the primitive.

Evidence: [first-order answers][fo], [constructor tags, keyed children][ct].

[fo]: ../../../../spikes/first-order-types/README.md#first-order-types
[ct]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
