---
label: EFFECT_PLAIN_BUNDLE
standing: bare
verify: >-
  cd spikes/effect-flavor && pnpm install && rm -rf trash/bundle-check &&
  mkdir -p trash/bundle-check && cd trash/bundle-check &&
  printf 'export * from "../../src/store-plain.ts";\nexport * from "../../src/store-effect.ts";\n' > barrel.ts &&
  printf 'import { Layer, ManagedRuntime } from "effect";\nexport const rt = ManagedRuntime.make(Layer.empty);\n' > sidefx.ts &&
  printf 'export * from "../../src/store-plain.ts";\nexport * from "./sidefx.ts";\n' > barrel-sidefx.ts &&
  printf 'import { plainStore } from "./barrel.ts";\nconsole.log(plainStore);\n' > use-barrel.ts &&
  printf 'import { plainStore } from "./barrel-sidefx.ts";\nconsole.log(plainStore);\n' > use-sidefx.ts &&
  for e in ../../src/entry-plain.ts use-barrel.ts use-sidefx.ts; do
  ../../node_modules/.bin/esbuild $e --bundle --minify --format=esm --outfile=out-$(basename $e .ts).js; done &&
  test $(wc -c < out-entry-plain.js) -lt 400 && test $(wc -c < out-use-barrel.js) -lt 400 &&
  test $(wc -c < out-use-sidefx.js) -gt 50000 && ! grep -qi effect out-entry-plain.js
---

# The plain bundle holds no Effect code, unless a plain-path module uses Effect at module level

A minified esbuild bundle of the plain store handler is 257 bytes and
contains no mention of Effect. This is the acceptance test's "a bundle of the plain-handler build
contains no Effect code", and it holds with one condition.

- A barrel that re-exports both the plain and the Effect store still
  tree-shakes to 248 bytes, because the `effect` package declares itself
  free of side effects.
- If any module on the plain path does work with Effect at the top level,
  such as `export const rt = ManagedRuntime.make(Layer.empty)`, the plain
  bundle grows to 56,754 bytes, since the bundler must keep that call.

So the plain and Effect adapters must be separate packages, and the
flavor adapter must run no Effect code when it is imported. The command
builds all three bundles in a scratch directory and checks the sizes.

Evidence: [answer 7][ef].

[ef]: ../../../../spikes/effect-flavor/README.md#answers
