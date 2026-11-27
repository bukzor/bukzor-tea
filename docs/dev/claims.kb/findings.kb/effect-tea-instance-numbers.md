---
label: EFFECT_TEA_INSTANCES
standing: bare
verify: |
  et() { gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/$1?ref=df46d6a4134b24ff452c9c9b112654a676a9c729"; }
  et src/compose.ts | sed -n 717,722p | grep -q 'const instance = ++gathered.starts' &&
  et src/compose.ts | sed -n 717,722p | grep -q 'wrapCommand(place, instance)' &&
  et src/compose.ts | sed -n 895,906p | grep -q 'instance !== entry.value.instance) return reject'
---

# effect-tea tags each child start with an instance number and rejects replies to an older one

When effect-tea starts a child, it gives it the next number from a
counter, and every command the child issues carries that number in its
envelope. When the reply comes back, the parent's `update` compares the
reply's instance with the one now at that place, and rejects the message
if they differ. So an id that is removed and later added again is a new
instance, and replies to the old one are refused.

This fixes a specific failure of keyed children: an id reused after
removal receiving the old row's late reply. The library's own tutorial
still advises never reusing ids, because a click in the view carries no
instance unless the view forwards one.

The declared-children layer of this spike's port did not take the
numbers, so it has the failure. Adding them would be a counter in the
model and one more field in the envelope; that was not built or tested.
The check reads the pinned source at `df46d6a`: the counter, the number
on each lifted command, and the comparison that rejects.

Evidence: [declared-routing, keyed children and failure][dr].

[dr]: ../../../../spikes/declared-routing/README.md#how-effect-tea-works
