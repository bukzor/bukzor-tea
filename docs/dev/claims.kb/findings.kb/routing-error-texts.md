---
label: ROUTING_ERROR_TEXTS
standing: bare
verify: >-
  cd spikes/constructor-tags && pnpm install &&
  rm -rf trash/noexpect trash/elm && mkdir -p trash &&
  cp -r src trash/noexpect &&
  sed -i 's|// @ts-expect-error \([A-Z][0-9a-z]*\)|// \1|' trash/noexpect/errors.ts &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["noexpect"]}' > trash/tsconfig.noexpect.json &&
  (pnpm exec tsc --noEmit -p trash/tsconfig.noexpect.json || :) &&
  cp -r ../elm-style-types/src trash/elm && cp probes/elm-compare.ts trash/elm/ &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["elm"]}' > trash/tsconfig.elm.json &&
  (pnpm exec tsc --noEmit -p trash/tsconfig.elm.json || :)
---

# How readable each reply-routing design's type errors are in TypeScript

Under one compiler (TypeScript 5.9.3) and one strict configuration, the
constructor-tag design's errors are as good as Elm-style's for every
mistake tried, and better than first-order's on a misspelt route.

- **Misspelt route.** First-order reports it on the `update:` property,
  nine levels deep, with a misleading hint about
  `exactOptionalPropertyTypes`. Its last line is still right:
  `Type '"Countr"' is not assignable to type '"Counter"'.` Constructor
  tag and Elm-style report one line, at the place the route is written.
- **Missing handler or source (T2).** One line in all three:
  `Property '"random/int"' is missing in type '{}' but required in type 'Handlers<...>'.`
- **Forgotten route** (a child's command returned unrouted). Long in all
  three, 11 to 15 lines, because parent and child message types are both
  named `Msg`; the last line names the mismatch. This is a property of
  nesting same-named types, not of the routing design.
- **Parent ignores a child's message (T1).** The same in all three: the
  error names the whole `update` function rather than the missing case.

The constructor-tag spike regenerated the Elm-style errors under 5.9.3 so
that the comparison shares a compiler; the Elm-style spike itself pins
TypeScript 7.

Evidence: [errors side by side][table], [first-order errors][fo].

[table]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
[fo]: ../../../../spikes/first-order-types/README.md#answers-to-the-brief
