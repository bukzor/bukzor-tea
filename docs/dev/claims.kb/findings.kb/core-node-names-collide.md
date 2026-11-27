---
label: CORE_NODE_NAMES
standing: bare
verify: |
  (cd spikes/runtime-loop && pnpm install --silent &&
    node --input-type=module -e '
      import assert from "node:assert/strict";
      import { none, run } from "./run.ts";
      const seen = [];
      const note = (c) => void seen.push(c.type);
      const handlers = { none: note, batch: note, tag: note };
      const go = (cmd) => run({ init: [0, cmd], update: (m) => [m, none], subscriptions: () => none }, { handlers, sources: {} });
      go({ type: "none" });
      assert.deepEqual(seen, [], "a user command named none is dropped, never handled");
      assert.throws(() => go({ type: "batch" }), TypeError);
      assert.throws(() => go({ type: "tag" }), TypeError);
      assert.deepEqual(seen, []);
    ') || exit
  (cd spikes/python-loop && uv sync -q && uv run python -c '
  from dataclasses import dataclass
  import tea
  from tea import Loop, Program

  @dataclass(frozen=True)
  class Batch:
      n: int

  @dataclass(frozen=True)
  class Tag:
      n: int

  empty = tea.Batch(())
  seen = []
  handlers = {Batch: lambda c, r: seen.append(c), Tag: lambda c, r: seen.append(c)}
  Loop(Program((0, Batch(1)), lambda m, x: (m, empty), lambda m: empty), handlers, {})
  Loop(Program((0, Tag(3)), lambda m, x: (m, empty), lambda m: empty), handlers, {})
  assert seen == [Batch(1), Tag(3)], seen
  ')
---

# With string discriminants, the core's node names are the user's names

When the core tells its own nodes apart from a user's leaf by a string
(`type: "none"`, `"batch"`, `"tag"`), those three strings can no longer
name a user command. A user command with one of them is taken for the
core's node: `none` is silently dropped, and `batch` or `tag` throws
when the core looks for the fields it expects. The runtime-loop spike
(first-order, `type` discriminant) shows both.

- A command named `none` is never handed to its handler, with no error.
- A command named `batch` or `tag` raises a `TypeError` inside the drain.

Python has no such collision. The loop routes by the command's class,
and a user class named `Batch` or `Tag` is a different class from the
core's, so its handler is called. The check above runs that.

The constructor-tag design avoids the three bare names but moves the
question to a field: its nodes are told apart by a `$` field, so a
request that itself has a `$` field would be misread as a node. The
spike names this and did not test it.

This finding is where [the node-namespace decision][ns] comes from.

Evidence: [runtime-loop, what I would change][rl] (its F6 clause),
[Python loop, point 5][pl], [constructor tags, not tested][ct].

[ns]: ../decisions.kb/core-node-namespace.md
[rl]: ../../../../spikes/runtime-loop/README.md#what-i-would-change-in-the-spec
[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
[ct]: ../../../../spikes/constructor-tags/README.md#not-tested
