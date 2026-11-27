---
label: ELM_CMD_OPACITY
standing: bare
verify: |
  page() { curl -sfL "$1" | sed 's/<[^>]*>//g' | tr -s ' \n' ' '; }
  cmds=$(page https://elm-program-test.netlify.app/cmds.html) &&
  echo "$cmds" | grep -c 'Elm does not currently provide a way to inspect Cmd values' &&
  echo "$cmds" | grep -c 'define a new type that we can inspect' &&
  elmer=$(page https://discourse.elm-lang.org/t/elmer-an-elm-testing-tool/232) &&
  echo "$elmer" | grep -c 'Http.send from elm-lang/http stores a function that captures the values it needs' &&
  echo "$elmer" | grep -c 'any Task can contain a function if Task.andThen was used' &&
  page https://redux-loop.js.org/docs/tutorial/Testing.html | grep -c 'always pass a referenceable function to a cmd'
---

# Elm cannot inspect a command, and testers rebuild a first-order effect type beside it

Elm's own testing documentation says Elm does not provide a way to
inspect a `Cmd` to see which commands it represents. The reason a
community thread gives is that a command may hold a function: `Http.send`
stores a function that captures the values it needs, and any `Task`
built with `Task.andThen` contains one. So opacity is not an accident of
`Cmd`; it is what a function inside a command does. That is direct
evidence for the spec's reading of Elm-style commands.

The cost shows in what testers do. The prescribed workaround in
elm-program-test is the user's own effect type, returned from `update`,
with a `perform` that turns it into a `Cmd` and a `simulate` that turns it
into a simulated one. A reader of that pattern complains that `perform`
and `simulate` end up near-duplicates (seen only as a search snippet, not
opened). redux-loop's testing guide tells users to pass a referenceable
function to a command, because functions bound from the same function
are not equal.

The check fetches three pages and matches the quoted sentences. It
reproduces the quotations, not the inference from them, and the claim
that Elm's core team gave no reason for the opacity is "not found", not
shown.

This is the strongest prior-art support for a data command, in either
the first-order or the constructor-tag form.

Evidence: [prior-art, why Elm's Cmd is opaque][pa].

[pa]: ../../../../spikes/prior-art/README.md#why-elms-cmd-is-opaque-and-what-it-cost-testing
