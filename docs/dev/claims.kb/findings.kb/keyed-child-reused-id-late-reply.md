---
label: KEYED_ID_REUSE
standing: bare
verify: |
  cd spikes/integrated-typescript && pnpm install --silent &&
  node --test --test-name-pattern='added again' test/program1.test.ts >/dev/null &&
  node --test --test-name-pattern='late reply is ignored' test/program1.test.ts >/dev/null
---

# In a keyed list with no instance number, a removed row's late reply reaches a new row with the same id

In the TypeScript integrated core, a row removed and then added again
under the same id receives the old row's late reply. The old reply
carries only the route `{type: "Row", id}`, and the new row, fresh from
`init`, has the same route, so its `step` becomes the old row's reply, 10.
A reply to a row that was removed and not re-added is ignored.

This is the hazard that an instance number guards against, now measured
for a design that has none. The
integrated Python core avoids it by never reusing an id (the keyed list
counts upward), and its test covers only the removed-and-not-re-added
case; reuse was not tested there.

Evidence: [TypeScript][ts], [Python][py].

[ts]: ../../../../spikes/integrated-typescript/README.md#questions-from-the-brief
[py]: ../../../../spikes/integrated-python/README.md#decisions-with-no-front-runner-that-the-build-had-to-answer
