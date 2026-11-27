---
label: EFFECT_TEA_ROUTING
standing: bare
verify: |
  et() { gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/$1?ref=df46d6a4134b24ff452c9c9b112654a676a9c729"; }
  w=$(et src/compose.ts | sed -n 644,661p) &&
  test "$(echo "$w" | grep -c '_tag: place.name')" = 3 &&
  echo "$w" | grep -q 'instance,' &&
  echo "$w" | grep -q '^    command$' &&
  echo "$w" | grep -q '^    key$' &&
  echo "$w" | grep -q '^    message$' &&
  et src/compose.ts | sed -n 1029,1043p | grep -q 'wrapMessage(place'
---

# effect-tea's declared routing builds the same kind of envelope `wrap` does

The library effect-tea routes a child's command, subscription key and
message by lifting each to a plain object: the child's name, its id for
a keyed child, an instance number, and the payload under `command`,
`key` or `message`. That is a wrap template with the payload alongside,
the same idea as this spec's `wrap({type, id}, cmd)`. It differs in two
ways: the field names, and the instance number it adds (see
[its instance numbers][inst]).

What differs most is who writes the envelope. The parent declares its
children by name, and the library builds every envelope from the
declaration, so the parent writes no routing code. Declared routing is
therefore not a third data design: it is the first-order envelope, with
the wrapping done by the library. The brief and the prior-art survey had
treated it as a separate design.

The check reads the library's source at a pinned commit (`df46d6a`,
2026-11-27) with `gh api`: the three lifting functions, and the
composed command runner that maps a reply back with the child's
`wrapMessage`. Nothing was installed or run.

Evidence: [declared-routing, how effect-tea works][dr].

[inst]: effect-tea-instance-numbers.md
[dr]: ../../../../spikes/declared-routing/README.md#how-effect-tea-works
