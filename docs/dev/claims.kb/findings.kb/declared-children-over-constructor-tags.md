---
label: DECLARED_CHILDREN_OVER_TAGS
standing: bare
verify: |
  (cd spikes/integrated-typescript && pnpm install --silent && pnpm exec tsc --noEmit &&
    pnpm test >/dev/null && ./mutate.sh >/dev/null) &&
  (cd spikes/integrated-python && uv sync -q && uv run pyright && uv run pytest -q &&
    uv run python mutate.py | grep -q '^no-normalize [1-9][0-9]* failed')
---

# A declared-children combinator works over constructor tags in both languages, and equals hand routes only because it normalizes batches

The declared-children combinator, built on the core's public surface
only, ports to constructor tags in TypeScript and in Python and runs
under the real loop. The routes it writes equal the hand-written ones,
`structuredClone` and pickling included. That equality needs the
combinator to drop `none` from its batches and to unwrap a batch of one,
because the core's `batch` does not: without that step a parent of two
children that emit nothing returns `batch(none, none)` where the
hand-written parent returns `none`. A mutant that removes the step fails
a test in each language.

- **The parent's message type is derived.** In TypeScript, from the
  declaration by a mapped type, in the constructor-tag envelope
  (`{type: "Counter", value: C.Msg}`, and `{type: "Row", id, value}` for
  a keyed child). In Python, as the union of each child's constructor
  and the parent's own messages, solved from the children passed in.
- **The parent's model keeps its children visible.** TypeScript:
  `{own, children}`. Python: `Kept[Own]`, with each child's model keyed
  by its constructor class and read through the declaration, so a reset
  is `model.set(COUNTER, ...)`. A reset drops the child's `init` command
  in both.
- **A keyed list** starts and drops rows as the parent's own state lists
  them, each with its own subscriptions. A late reply to a dropped row is
  ignored in both.
- **Two mistakes still compile.** TypeScript refuses an own message named
  like a child, in one line that does not say "clash". Python's types
  cannot: an own message class equal to a child's constructor is
  accepted and the child wins at runtime, and reading a child the parent
  does not have raises `KeyError` at runtime.
- **Size**, formatted lines and non-blank non-comment lines: TypeScript
  171 and 145, Python 151 and 120 ([line counts][counts]).

Error texts are in [the TypeScript error finding][errors] and the
README for Python. Not tested: three or more levels of nesting, compile
time, editor hovers.

Evidence: [TypeScript][ts], [Python][py].

[counts]: core-line-counts.md
[errors]: integrated-typescript-error-texts.md
[ts]: ../../../../spikes/integrated-typescript/README.md#questions-from-the-brief
[py]: ../../../../spikes/integrated-python/README.md#declared-children-over-constructor-tags
