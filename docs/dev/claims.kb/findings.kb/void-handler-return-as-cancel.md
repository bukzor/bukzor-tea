---
label: VOID_HANDLER_CANCEL
standing: bare
verify: |
  cd spikes/integrated-typescript && pnpm install --silent && pnpm test >/dev/null &&
  grep -q 'typeof cancel === "function"' src/tea.ts &&
  mkdir -p trash/m-truthy && cp -r src test trash/m-truthy/ &&
  perl -0pi -e 's/typeof cancel === "function" && !done/cancel && !done/' trash/m-truthy/src/tea.ts &&
  out=$(node --test trash/m-truthy/test/program2.test.ts || :) &&
  grep -q 'c is not a function' <<<"$out"
---

# A handler typed to return `void` can return a non-function, which a truthy check would call as a cancel

In TypeScript, `Cancel | void` is a promise only in the type: a handler
may return any value at runtime. The adapter handler
`({canvas, scene}) => devices.get(canvas)?.draw(scene)` returns whatever
`draw` returns, and a core that keeps a returned value when it is truthy
(`if (cancel && !done)`, as every earlier TypeScript loop did) stores that
value and calls it on `stop`. The integrated core checks
`typeof cancel === "function"` instead. With the truthy check restored,
the GPU program's tests fail with `c is not a function`.

Under fail-stop the damage is worse than a failed `stop`: the `TypeError`
thrown by calling the stored value inside the fail-stop handler replaces
the error that caused the stop. Not tested: a cancel function that
itself throws, and the same hazard in Python, where the spike's handlers
return `None`.

Evidence: [TypeScript][ts].

[ts]: ../../../../spikes/integrated-typescript/README.md#answer
