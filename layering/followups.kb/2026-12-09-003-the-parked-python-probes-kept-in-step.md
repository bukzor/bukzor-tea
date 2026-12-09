---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - layering/followups.kb/CLAUDE.md
  - layering/policy.md
  - layering/python-claims.md
  - layering/python-strict.md
  - layering/python-builtins.md
---

# The parked Python probes, kept in step with the policy

**Parent:** <https:../followups.md> (wave 1)

## Problem Statement

The probes of how Python can hold a layer to the policy
(`layering/python-strict.md` with `python-strict.d/`, and
`layering/python-builtins.md` with `python-builtins.d/`) were written before
the policy named things as it now does. The work is parked, and the owner
rules that parked is mothballed, not frozen (PARKED): no new building, but
its pages and probes are kept in step at low effort, so they don't rot past
reading. Do that touch-up. The reader is someone who unparks this in a few
months knowing only the policy.

What has moved, all in `policy.md` and `python-claims.md`:

- A layer that holds one foreign system is a **binding**, named
  `bkz.bindings.X`, a sibling of `bkz.strict` and `bkz.world`, X being the
  name Python imports by (BINDINGS, BINDINGS_NAME, PAIR). The probes say
  "wrapper" and `bkz.strict.stdlib.X`, and the older builtins probe plain
  `stdlib.X`.
- What may name what (MAY_NAME): a binding may import its system and other
  bindings; a strict layer, strict layers and bindings.
- The interpreter of a binding's requests is `bkz.world.X`.

Rename the fixtures, the code that keys on the names (the runtime hook's
prefixes, `configure.py`'s map and platform names), and the pages' prose and
quoted output, so that every page and probe speaks the policy's words. Then
rerun both `check.sh` scripts and make the pages' quoted results match what
they now print. Behaviour should not change; if a rename forces a change of
mechanism, keep it minimal and say so in the page.

Not asked: new probes, new findings, closing any gap the pages list. Where
a page states something the policy now contradicts and a rename doesn't fix
it, don't redesign: mark it in the page in one plain sentence and list it in
your report.

**Scope (only these files):** `layering/python-strict.md`,
`layering/python-strict.d/`, `layering/python-builtins.md`,
`layering/python-builtins.d/`, this file.

## Steps

- [x] Baseline: both `check.sh` scripts run before any change (output kept in `/trash/layering-003/`).
- [x] Rename the strict probe: fixtures to `bkz.bindings.time` and `.os` (`pkgs/bindings-*`, `negative/binding/`), the runtime hook's prefixes, `configure.py`'s map and platform names (`bkzbindings-X`).
- [x] Rename the builtins probe: `stdlib.time` to `bkz.bindings.time`, `stdlib.world.time` to `bkz.world.time`, `stdlib.prelude` to `bkz.strict.prelude`.
- [x] Rewrite the prose of both pages to the policy's words.
- [x] Rerun both `check.sh` scripts and compare with the baseline.

## Decisions

- The runtime hook now covers `bkz.strict.*` and `bkz.bindings.*`, and a layer is the first three name parts for both; the old special case for the four-part wrapper name is gone. Its import check allows `bkz.strict.*` and `bkz.bindings.*` (MAY_NAME), so the quoted errors say so.
- A binding's platform is `bkzbindings-X`, X the module bound, replacing `bkzstrict-<layer dir>`, which would now read `bkzstrict-bindings-time`.
- The prelude (`withheld`, `hook`) is `bkz.strict.prelude`. The policy gives it no name (PRELUDE says what it holds); the old `stdlib` namespace is dead (STDLIB, BINDINGS_NAME). The brief did not list it; the rename was forced by the same change.
- Behaviour kept as it was, including where it now differs from the policy; the pages say so (see below). No mechanism changed. I tried a fix of the hook's "is this a layer" test for namespace packages and reverted it: the probe never imports a `bkz.*` module after installing the hook, so nothing forces it.
- `purelayer`, `rootlayer`, `strict`, `lax` and `layer-app` are names of fixtures in the builtins probe, not policy terms; left as they are.

## Open Questions

- Where the prelude lives, and whether its `hook` is the runtime package's (policy silent).

## Final report

- Checks: both `check.sh` scripts exit 0. Against the baseline, every line of output is the same except the renames (paths, `bkz.bindings.time`, `bkzbindings-X` platforms, the ImportError texts and two section titles) and the order of two files in the typing report. Error counts are the same: 11, 12, 0 and 9 in the strict probe; 3, 3, 12 and 2 in the builtins probe.
- Where it lives: `layering/python-strict.md`, `layering/python-builtins.md`, and the `.d/` directories beside them.
- Deviations from the brief: the prelude rename above; `configure.py` gained a small `platform()` helper to name the platforms.
- Marked in the pages, not fixed (the policy now contradicts the probe): (1) at run time a binding keeps its `__import__` and builtins unreduced, where MAY_NAME and BINDING_REQUESTS would hold it to its system and have it perform nothing; (2) the prelude's `hook` imports the standard library from inside the strict namespace (NO_STDLIB); (3) the builtins probes' layers are top-level packages, not `bkz.strict.X`, and the one-definition hook's layer test would fail on a namespace package; (4) the strict probe has no `bkz.world.X`, so a binding's requests have no interpreter.
- Not touched: `policy.md`, `python-claims.md` (its TYPING_GAPS still says "a wrapper's own `sys.platform` tests"; the coordinator's file).
- Remove or simplify: `UNRESTRICTED`'s `root` fixture and `app` are the world side in all but name; one would rename them when the probe is unparked.
