---
label: INLINE_HANDLER_NOINFER
standing: bare
verify: |
  cd spikes/integrated-typescript && pnpm install --silent && pnpm exec tsc --noEmit &&
  grep -q 'NoInfer<Handlers<CL>>' src/tea.ts && grep -q 'NoInfer<Sources<SL>>' src/tea.ts &&
  mkdir -p trash/noinfer && cp -r src trash/noinfer/ &&
  sed -i 's/NoInfer<\(Handlers<CL>\|Sources<SL>\)>/\1/' trash/noinfer/src/tea.ts &&
  printf '%s\n' '{"extends":"../../tsconfig.json","include":["src"]}' > trash/noinfer/tsconfig.json &&
  out=$(pnpm exec tsc --noEmit -p trash/noinfer/tsconfig.json || :) &&
  grep -q "error TS7006: Parameter 'q' implicitly has an 'any' type" <<<"$out"
---

# An inline handler's parameters are implicitly `any` unless `run` wraps its handler set in `NoInfer`

Written inline in the `run` call, a handler such as
`{"random/int": (q, reply) => reply(q.max)}` has implicit-`any`
parameters under strict TypeScript, because the handler set is a second
place from which the leaf set could be inferred. Wrapping `Handlers<CL>`
and `Sources<SL>` in `NoInfer` in `run`'s options fixes it: the leaf set
comes from the program only, and the missing-handler error text is
unchanged. The constructor-tag spike never met this, because its tests
annotated every handler. The check removes the two wrappers in a copy and
shows the error.

Evidence: [TypeScript README][ts].

[ts]: ../../../../spikes/integrated-typescript/README.md#answer
