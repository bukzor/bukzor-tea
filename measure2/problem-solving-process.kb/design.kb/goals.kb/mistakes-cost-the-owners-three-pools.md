---
label: THREE_COSTS
standing: user
why:
  - scale-follows-trust.md
authority:
  address: "25182370"
  words: "Expensive mistakes are ones that incur \"significant\" expenditures against (at least) one of those three."
  about: what makes a mistake expensive, and so what an agent may decide without asking
---

# A mistake is expensive when it spends significantly from one of three pools

The owner's costs are their own time, their Fable quota, and their
generic-pool Claude quota. A mistake is expensive when it incurs a
significant expenditure against at least one. Where being wrong, or
changing one's mind later, is cheap in all three, an agent may decide
without asking.

> [!@bukzor] 2026-12-13, 25182370
>
> My chief costs are:
> 1. My own, human time. My lifespan is limited :)
> 2. My claude fable quota.
> 3. My claude quota, generic pool.
> Expensive mistakes are ones that incur "significant" expenditures against (at least) one of those three.

> [!@bukzor] 2026-12-13, 25182370, of what an agent may decide without asking
>
> Whereever "getting it wrong" or "changing our mind later" would be cheap/efficent in those asset pools.

> [!@bukzor] 2026-12-16, 25182370, of what cost is
>
> more: filesystem usage, in three flavors: bytes, inodes, btrfs metadata
> / these are comparable to claude quota, as work will halt if the "global
> quota" (the physical allowances) is expended / but somewhat less
> expensive than claude quota, as it just expends wall-time (usually) to
> rectify, not dollars / on the other hand, wall-time is the resource we
> can't make more of

> [!@bukzor] 2026-12-16, 25182370, correcting the same day
>
> claude quotas *can* be refilled via dollars, via the "extra credits"
> flow, and I probably would if my wall-time costs would be large enough
> or i found the paused work high-enough urgency

> [!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan,
> vetoable: what the two rulings above change. The machine's shared
> quotas (free bytes, free btrfs metadata, free entries where the
> filesystem counts them) are rows of the launch's table,
> `measure2/packages/launch/src/launch/bounds.yaml`, read before
> anything is launched: a warning below one level, a refusal below the
> other, the numbers said either way. A Claude quota run out is a stop,
> and the choice between waiting and paying for more is the owner's: the
> process says so and never chooses.
