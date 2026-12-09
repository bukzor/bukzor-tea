---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
