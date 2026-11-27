---
label: ROUTING_NONE_COLLAPSES
standing: bare
verify: |
  (cd spikes/first-order-types && pnpm install --silent &&
    node --input-type=module -e '
      import assert from "node:assert/strict";
      import { none, tag, wrap } from "./src/tea.ts";
      assert.equal(wrap({ type: "X" }, none), none);
      assert.equal(tag("A", tag("B", none)), none);
    ') || exit
  (cd spikes/constructor-tags && pnpm install --silent && pnpm test) || exit
  (cd spikes/python-types && uv sync -q && uv run pytest -q -k no_op_at_any_depth)
---

# Routing `none` has to return `none`

If routing a command that does nothing returned a routed node, a test
could not write "this update issues no command" as `none`. It would
have to spell out every level of nesting around an empty command. So
the routing function returns `none` itself when given `none`, at every
depth.

- First-order: `wrap` returns `none` for `none`, and `tag` is `wrap`;
  the check above asserts it for two levels.
- Constructor tag: the same rule, in `map`. Its test asserts that the
  command from a no-op two levels down equals `Cmd.none`, and the
  spike's mutation check shows that removing the rule fails that test.
- Python: a no-op at any depth equals the empty command, asserted by a test.

A deliberately wrong tag still gives a readable diff, so collapsing
`none` costs nothing in failure messages.

Evidence: [first-order answers][fo], [constructor tags][ct],
[Python equality tests][py].

[fo]: ../../../../spikes/first-order-types/README.md#answers-to-the-brief
[ct]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
[py]: ../../../../spikes/python-types/README.md#q2-and-d2-is-frozen-dataclass-hash-enough
