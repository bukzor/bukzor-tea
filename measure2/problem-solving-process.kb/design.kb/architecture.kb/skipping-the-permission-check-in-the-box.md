---
label: PERMISSION_FLAG
standing: open
holder: user
why:
  - what-a-run-can-see.md
  - a-run-sees-only-its-binds.md
---

# Does the box cover what Claude's permission check covers?

Held meanwhile: a run launched through `bin/boxed` is launched with
`--dangerously-skip-permissions`, and a run launched any other way never
is. The flag also switches off the owner's own deny rules. The owner
works from this answer, provided the box covers what the permission
check would have; the audit that shows whether it does closes the claim.

> [!@bukzor] 2026-12-15, 25182370, answering whether boxed runs should
> skip Claude's own permission check
>
> well, i'm not worried very much about rm -rf if we're using bwrap.
> are we?

> [!@bukzor] 2026-12-15, 25182370, same answer
>
> as long as we cover what "would be" covered by not skipping
> permissions with our "boxing". I think we can proceed that direction.
> Sounds like that may be the simplest path forward? That would need an
> audit of what safety is lost with --dangerously-skip-permissions and
> whether "boxed" covers it.

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the audit is
> step 3 of `measure2/process-cases.kb/2026-12-13-003-one-launch-in-the-box.md`,
> in flight. Closed by that audit finding every refusal the permission
> check makes inside the box either repeated by the box (a path not
> bound, a write to a read-only mount) or harmless there, with the
> remainder named for the owner. A deny rule the box does not repeat,
> or a case the flag hurts, reopens the answer.
