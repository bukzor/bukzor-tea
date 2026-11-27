---
label: RESOURCE_HOME_FACTORY
standing: open
why:
  - ../../findings.kb/factory-resource-leak.md
---

# A per-run factory holds the resource and acquisition is a command

The adapter is a factory called once per run. It holds the device in a
closure, acquisition is a command with one reply, and loss is a second
subscription keyed by a generation number, with re-acquisition a new
command. This is the plan's hypothesis 10.

What it keeps: the existing Terms. Nothing new is named, and handlers
stay ordinary.

What it costs: `stop` does not reach the device, so the application must
call `dispose()` itself ([finding][leak]). Keeping F9's promise needs a
lifecycle hook the spec does not provide. It also draws in `render` in
its natural pairing, though it need not.

What it would change in `SPEC.md` if chosen: F9 and Addendum A.1 gain a
stop hook on a handler set, or an instruction to applications to
dispose.

[leak]: ../../findings.kb/factory-resource-leak.md
