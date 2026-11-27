---
label: RESOURCE_HOME_SUBSCRIPTION_OWNS
standing: agent
why:
  - ../../findings.kb/subscription-owned-resource.md
  - ../../findings.kb/factory-resource-leak.md
  - ../../findings.kb/front-runners-in-one-core.md
  - ../../findings.kb/draw-device-link-is-a-name.md
  - ../../findings.kb/prior-art-resource-homes.md
---

# A source owns the resource, for as long as its subscription is listed

A resource is a long-lived handle owned by a source for as long as that
source's subscription is live. `subscriptions(model)` lists a
`gpu/device` subscription; the source acquires the device, replies
`ready`, `lost` or `failed`, re-acquires after a loss by itself, and
destroys the device in its stop function. Commands reach the device by a
name carried as data, such as `canvas: "main"`. A per-run factory
survives only as the scope in which the source and the draw handler
share a map from name to device.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps: the core unchanged. The core's `stop` destroys the device,
a late device is destroyed, and a loss does not restart the source
because the subscription is unchanged ([finding][owned]). The same holds
in the integrated cores in both languages, where fail-stop also destroys
the device ([composition][comp]). Elm and
Hyperapp each put the resource beside the program rather than in it
([prior art][prior]).

What it costs:

- A draw addressed to a name with no live device subscription is not a
  type error, and the draw is dropped without a report: the link between
  a command and the subscription that owns its resource is a name, which
  T2 cannot see. Tested in both languages, for a program that never lists
  the device and, in TypeScript, for a misspelt name ([draw
  link][link]).
- Re-acquiring immediately and forever after a loss is a retry storm
  on a real device; an adapter needs a backoff or a cap, or ends after
  one loss and lets the program re-subscribe by changing a field in the
  subscription. Open point, untested.
- IndexedDB (program 3), argued only: an `idb/connection` source keyed by
  `{db, version}` would own the connection and reply `open`, `blocked`,
  `versionchange` and `closed`. A transaction on a closed connection
  throws, unlike a draw on a lost device, so the handler must catch and
  reply a failure. Open point, untested.
- Buffers filled from the model must be re-uploaded after
  re-acquisition: the program sees `ready` again and re-emits an upload.
  Not written.

What it would change in `SPEC.md` if chosen:

- Terms: a row "Resource": "A long-lived handle owned by a source for as
  long as its subscription is live; commands reach it by a name carried
  as data, and a command for a name with no live owner is dropped."
- Addendum A.2: a `tea-webgpu` sketch in the shape of the spike's
  `src/d-subscription.ts`.

[owned]: ../../findings.kb/subscription-owned-resource.md
[prior]: ../../findings.kb/prior-art-resource-homes.md
[comp]: ../../findings.kb/front-runners-in-one-core.md
[link]: ../../findings.kb/draw-device-link-is-a-name.md
