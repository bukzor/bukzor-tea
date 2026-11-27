---
label: INTEGRATED_ERROR_TEXTS
standing: bare
verify: |
  cd spikes/integrated-typescript && pnpm install --silent &&
  mkdir -p trash/noexpect && cp -r src/. trash/noexpect/ &&
  sed -i 's|// @ts-expect-error \([A-Z][0-9]\)|// \1|' trash/noexpect/errors.ts &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["noexpect"]}' > trash/tsconfig.noexpect.json &&
  out=$(pnpm exec tsc --noEmit -p trash/tsconfig.noexpect.json || :) &&
  grep -q "Type '\"Stp\"' is not assignable to type '\"Key\" | \"Step\"'. Did you mean '\"Step\"'?" <<<"$out" &&
  grep -q "Type '\"Countr\"' is not assignable to type '\"Reset\" | \"Counter\"'. Did you mean '\"Counter\"'?" <<<"$out" &&
  grep -q "Property 'Countr' does not exist on type '{ readonly Counter: Model; }'. Did you mean 'Counter'?" <<<"$out" &&
  grep -q "Type 'Program<Model, Msg, RandomInt, KeydownSub>' is not assignable to type 'never'." <<<"$out" &&
  grep -q "Type 'number' is not assignable to type 'Key'." <<<"$out" &&
  [ "$(grep -c "exactOptionalPropertyTypes" <<<"$out")" -ge 4 ]
---

# In the integrated TypeScript core, a misspelt route or child is one line, and a route with the wrong payload type is seven lines under a misleading hint

The integrated core's errors are as the constructor-tag spike measured
them, with one exception. A missing handler, a missing source, a misspelt
variant at the constructor, and a closure passed as a route are each one
or two lines. The declared-children combinator's errors are one line
each: a misspelt child in a message dispatched three levels deep, a
misspelt child read from the model, and an own message named like a child
(which says the parent program is not assignable to `never`, and does not
say "clash").

The exception is a route whose payload is not the leaf's reply type
(`Cmd.map(KeyPressed, randomInt(1, 10))`). It reports on the argument in
seven lines, ends `Type 'number' is not assignable to type 'Key'.`, and
carries the `exactOptionalPropertyTypes` hint on its first lines, which
points at the wrong thing: the reply type now rides on an optional brand,
and the hint is about that brand, not about the mistake.

The check strips the `@ts-expect-error` directives from a copy of the
spike's type-level checks and compiles it, and looks for each text above.

Evidence: [TypeScript README][ts].

[ts]: ../../../../spikes/integrated-typescript/README.md#questions-from-the-brief
