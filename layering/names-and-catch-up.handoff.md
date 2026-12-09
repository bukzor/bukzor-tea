---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - CLAUDE.md
  - layering/policy.md
  - layering/benefits.md
  - layering/lean/README.md
  - layering/kids-finance.md
---

# The owner's names for the benefits, and three things caught up

A handoff from the session `python-layering` to its sub-agent. The brief
(this part) is the coordinator's; the sections from Steps on are yours.

## Problem Statement

The owner ruled on names and on one new rule; the pages still use the old
words. Bring them in step. This is mechanical work with one small proof.
The readers are the owner and later sessions, who will know only the new
words.

**1. The benefits take the owner's names** (`benefits.md`, WANTED, has them).
Rename the labels, and every citation of them under `layering/`:

| Now | Becomes |
| --- | --- |
| ALONE | HERMETIC |
| DETERMINED | DETERMINISTIC |
| BOUNDED | STRONG_BOUNDARIES |
| ONE_FACE | ONE_OWNER |
| WIRING | WIRING_DECLARED |
| TESTED_BELOW | TESTED_WITHOUT_DEPENDENTS |

A layer's dependents are the layers that reach it. Reword
TESTED_WITHOUT_DEPENDENTS to say "without its dependents" where it says
"nothing above the layer", and fold WANTED's notes on names into the claims
so that WANTED only lists what the owner holds as goals.

**2. A limited blast radius.** The owner wants CONTAINED, BY_OPERATIONS and
FOREIGN_DECLARED derived from one higher benefit, "limited blast radius". Add
it as BLAST_RADIUS, the owner's (`!`), stated plainly (what a change can
break is limited, and readable from the declarations), with those three
beneath it. Say in a `//` note what, if anything, it claims beyond the
three.

**3. AMEND_ONE covers more than bindings.** The owner: it "should be
generalized -- this only covers bindings as written". Restate it from
TOGETHER for any layer and its world side, bindings as one case, held `?+`
with what would close it.

**4. "Test support" is "testing"**, the owner's word, accepted: "testing: the
tested tools used by tests but not prod". The label TEST_SUPPORT becomes
TESTING, and the prose follows everywhere under `layering/`, the Terms of
`policy.md` gaining an entry. The group is already written `[testing]`. Read
each sentence after changing it: "a layer's testing" is right, "its test
layer" is a different thing and stays.

**5. Kids' finance's test groups stop repeating their layer's edges**
(TEST_INHERITS: a test layer sees what its layer sees). `layers.py` gives a
tests group its layer's edges; each `pyproject.toml` group then lists only
what the tests need beside. Keep `check.sh` green, the negative check
included, and correct the page where it says the groups repeat.

**6. The Lean follows.** In `layering/lean/`: rename the modules and
theorems to the new labels; prove the graph half of
TESTED_WITHOUT_DEPENDENTS from ACYCLIC and the new rule
TESTS_NAME_NO_DEPENDENT (a test layer declares nothing that reaches its
layer, besides the layer itself), with a counter-model for the rule; and
bring `README.md` in step, finding 8 included. `check.sh` passes with no
`sorry` and no warning. Then re-mark TESTED_WITHOUT_DEPENDENTS in
`benefits.md` as far as the proof reaches, in the form the other certified
claims use.

Rules of the work:

- A document says what holds now; how it came to say so goes in the commit
  message. No "formerly", no "renamed from".
- A `!` keeps its sense. You may reword it to the new words.
- Before renaming a label, `grep -rn LABEL layering/ python/ docs/`. Fix
  every citation under `layering/` except `layers-within-layers.*`, which is
  another session's. A citation elsewhere is not yours: list it in your
  report and leave it.
- Make prose changes with the Edit and Write tools. `git mv` for files.
- Commit by path as each numbered part is done
  (`git commit-files PATHS -- -m MSG`; `git add` a new file first). Never
  commit bare. Do not push.
- Finish with `layering/lean/check.sh`, `layering/kids-finance.d/check.sh`
  and `layering/python-tea.d/check.sh` green, and a check that every `<-`
  label in the three ledgers is defined in one of them.
- Scratch goes in `/trash/layering-names/` at the repo root.

**Scope (only these files):** everything under `layering/` except
`layers-within-layers.brief.md`, `layers-within-layers.md` and
`layers-within-layers.d/`; and this file.

## Steps

## Decisions

## Open Questions

## Final report
