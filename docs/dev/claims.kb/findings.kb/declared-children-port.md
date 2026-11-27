---
label: DECLARED_CHILDREN_PORT
standing: bare
verify: |
  cd spikes/declared-routing && pnpm install && pnpm exec tsc --noEmit && pnpm test &&
  test "$(wc -l < src/declared.ts)" -le 145 &&
  grep -q ' from "\./tea\.ts"' src/declared.ts &&
  ! grep ' from "' src/declared.ts | grep -qv ' from "\./tea\.ts"'
---

# A declared-children layer of about 140 lines sits on `wrap` and writes the routes

The declared-routing spike ported the useful half of effect-tea without
Effect: `parent<Own>()({Left: counter, Right: counter})({init, ...})`
derives the parent's message union and does every `wrap`, and
`byId(program, own => ids)` declares keyed children that start and drop
as the parent's own state lists them. It is 139 lines
(`src/declared.ts`) and imports only the core's public API.

- It produces the hand-written value: the nested program's command is
  deep-equal to `tag("Panel", tag("Counter", tag("Step", ...)))`, so
  tests and the wire format are unchanged.
- The parent's model keeps its children visible and writable, as
  `{own, children}`, so a reset is a plain assignment (F11). None of
  effect-tea's events, outputs or `tell` are needed.
- Its type errors are one line each: a misspelt child in a dispatched
  message three levels deep, and a misspelt child read from the model.
  The nine-level tag error of the first-order design cannot occur,
  because no parent writes a tag. The missing-handler error at `run` is
  unchanged.
- No annotation was needed beyond `parent<Own, OwnMsg>()`, including the
  `ids` callback of `byId`.
- Keyed rows start on add, drop on remove, and a late message for a
  dropped row returns the model unchanged.

Not covered by this spike: it was not run under the real loop (`run` is
only declared; the integrated cores ran a combinator under their loops,
over constructor tags, in [a later finding][later]), an own message whose tag equals a child's name is accepted and
the child wins at runtime (effect-tea refuses it with `NoClash`), and a
reset by assignment drops the child's `init` command. The check
bounds the line count and confirms that every import in the layer is from
the core, `tea.ts`.

Evidence: [declared-routing, the port][dr].

[dr]: ../../../../spikes/declared-routing/README.md#the-port-srcdeclaredts
[later]: declared-children-over-constructor-tags.md
