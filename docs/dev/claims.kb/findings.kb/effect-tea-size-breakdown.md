---
label: EFFECT_TEA_SIZE
standing: bare
verify: |
  et() { gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/$1?ref=df46d6a4134b24ff452c9c9b112654a676a9c729"; }
  test "$(et api/effect-tea.api.md | wc -l)" = 777 &&
  test "$(et src/compose.ts | wc -l)" = 1738
---

# About half of effect-tea's API is composition and routing

effect-tea's public API report is 777 lines. Sorting its 762
declaration lines by concern, the spike put 385 (51%) in composition and
routing, 145 (19%) in coupling to Effect, and 232 (30%) in the program
core. In the source, `compose.ts` is 1738 of 4468 non-test lines (39%).
So most of the library's size is the routing design, not Effect, and
most of the routing design is the cost of keeping child state where the
parent cannot see it: events, external messages, outputs, `tell`,
instances and the types that police them.

Only the two sizes in the check are reproduced by the command: the report
and `compose.ts`, at the pinned commit. The 51% rests on the spike's
hand assignment of each declaration to a concern, and its own account
says a different assignment of three or four names moves about 30
lines. Read the 51% as the spike's judgment of "about half", not as a
measured fraction; the 4468 total was not recounted here either.

The consequence for this library is the spike's: take the half that
writes the wraps, and not the half that hides child state. See
[the child-routing decision][crd].

Evidence: [declared-routing, how effect-tea works, size][dr].

[crd]: ../decisions.kb/child-routing-declaration.md
[dr]: ../../../../spikes/declared-routing/README.md#how-effect-tea-works
