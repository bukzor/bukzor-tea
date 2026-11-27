---
label: A2_IDB_CONNECTION
standing: agent
---

# The Addendum's IndexedDB sketch opens a connection on every get and never closes it

Addendum A.2's `idbGet` sketch should close the connection it opens.

> [!DRAFT] agent-authored 2026-11-27, vetoable

As it stands it reads:

> ```ts
> openDB(cmd.db)
>   .then((db) => db.get(cmd.store, cmd.key))
> ```

Every `get` opens a new connection and nothing calls `db.close()`. An
open connection blocks a later version upgrade of the same database, so
an application that uses the sketch as written can never upgrade its
schema while it runs. The sketch also cannot react to `versionchange`,
because no connection lives long enough to hear it.

This is from reading the sketch, not from a run: the GPU-resources spike
argued it while checking whether its answer for long-lived resources
also serves acceptance program 3 ([argument][gpu]). Nothing was
executed against IndexedDB.

Proposed minimal fix to the sketch, which holds whatever is decided
about where long-lived resources live:

> ```ts
> openDB(cmd.db)
>   .then((db) => db.get(cmd.store, cmd.key).finally(() => db.close()))
> ```

The fuller fix, a connection owned by a subscription, depends on the
resource-home decision and lives in its candidate.

[gpu]: ../../../../spikes/gpu-resources/README.md#does-the-same-answer-serve-program-3
