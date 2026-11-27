---
label: SYNC_READS_SEED_IN_MODEL
standing: open
why:
  - ../../findings.kb/prior-art-sync-reads.md
---

# Random numbers come from a seed in the model; `update` calls a pure generator

The model holds a seed. `update` calls a pure generator with the seed and
gets back the value and the next seed, and stores the new seed. No command
is made and no message comes back: the value is available in the same call.
This is the shape of Elm's `Random.step : Generator a -> Seed -> (a, Seed)`
([prior art][pa]). No spike built it; what follows is argued.

What it keeps:

- A read with no round trip and no handler. A test of `update` is
  deterministic by construction: the same seed gives the same numbers.
- The model records the whole history of the randomness, which helps
  replay and logging.

What it costs:

- It covers random numbers only. The current time is not a function of a
  seed, so the clock still needs a command or a subscription, and the
  decision stays open for it.
- The program has to thread the seed through its model and every child's
  model, and it needs a first seed from somewhere, which is itself a read
  (a command at start, or a value passed in).
- A generator library is needed in each language. Python's `random` module
  is impure and global, so the Python version needs its own seeded
  generator type.
- It adds a convention for users, not a feature of the core, so the core
  does not change.

What it would change in `SPEC.md` if chosen:

- D4, resolved: "Random numbers come from a seed in the model. Reading the
  clock is a command or a subscription." The spec would have to say which
  for the clock, so a second decision follows.

[pa]: ../../findings.kb/prior-art-sync-reads.md
