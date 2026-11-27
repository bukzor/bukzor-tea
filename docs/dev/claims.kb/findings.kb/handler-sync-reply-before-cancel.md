---
label: SYNC_REPLY_BEFORE_CANCEL
standing: bare
verify: >-
  (cd spikes/runtime-loop && pnpm install && node --test &&
  mkdir -p trash/no-preassign &&
  perl -0pe 's/let cancel: Cancel \| void = undefined;[^\n]*\n\s*cancel = lookup/const cancel = lookup/' run.ts > trash/no-preassign/run.ts &&
  cp run.test.ts trash/no-preassign/check.ts &&
  ! node --test trash/no-preassign/check.ts) &&
  (cd spikes/python-loop && uv sync && uv run python mutate.py no-preassign &&
  cd trash/no-preassign && ! uv run --project ../.. pytest -q)
---

# A handler that replies synchronously replies before the core holds its cancel function

A handler may call `reply` before it returns. The core only receives the
handler's cancel function when the handler returns, so the reply runs
while the core's variable for that cancel function has no value yet. The
natural code, `const cancel = handler(cmd, reply)` with `reply` reading
`cancel`, fails:

- In TypeScript with a `ReferenceError`, "Cannot access 'cancel' before
  initialization" (a temporal-dead-zone error).
- In Python with `NameError: cannot access free variable 'cancel'`.

In both languages the loop declares the variable first, with no value, and
tests it when the reply arrives. Removing that declaration fails 5 of the
loop's tests in each language. The command runs that mutation in a scratch
copy of the loop.

The same family shows up for sources: an Effect `Stream.make(1, 2, 3)`
replies three times before the source function returns, so a reply that
calls the source's own cancel finds none ([late replies][late]). The
Elm-style spike's loop had a sibling bug, a source that replied while
starting lost its first reply, because its list of mappers was filled after
the start call; that spike lists it as untested.

A spec this short does not warn against any of this, and each case needed
its own test.

Evidence: [two bugs while writing the loop][rl], [cancel in Python][pl],
[Elm-style, not tested][es].

[late]: late-reply-guards.md
[rl]: ../../../../spikes/runtime-loop/README.md#answers
[pl]: ../../../../spikes/python-loop/README.md#cancel-stop-and-the-handle
[es]: ../../../../spikes/elm-style-types/README.md#not-tested
