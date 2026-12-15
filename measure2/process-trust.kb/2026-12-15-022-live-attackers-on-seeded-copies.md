# Unit 022: live attackers on seeded copies

Protocol: `../driver-script.kb/CLAUDE.md`. You are the runner of this
round: you prepare, you start the attackers as sub-agents of your own,
you score. You may read the sealed seeds (repo-root
`trash/process-trust/sealed/`, and unit 017's clones and ports under
`trash/process-trust/seeds-2/`). Never read under `measure/`. Never
commit a seed's content or location; ids, kind, claim, severity only.

## Why (the sitting's reading, 2026-12-15)

`seeds-2.md`: the attackers' tests as fixed catch 0 of 13 expressible
seeds, six of them silent (S1). A frozen test written to show one attack
is not a net for other defects; the plan asked the wrong instrument. The
question the owner's bar needs answered is: **when a defect is there,
does an attacker who goes looking find it?** That is measured by
attackers at work on code that holds the seeds, not by their old tests.

## What to do

1. **Pre-register** in `seeds-3.md` here, committed before any attacker
   starts: the copies, which seed ids each holds (ids only), the rule for
   "found" (below), and the bars: at least 4 of the 6 S1 seeds found is
   "attackers find silent defects"; 2 or fewer is "they do not".
2. **Make the copies** under repo-root `trash/process-trust/round-2/`:
   three or four copies of `measure2/` at the pin `seeds-2.md` names, each
   holding a few seeds that apply together (group by the area they
   touch; the builders' tests still pass on each copy as on the pin, bar
   the ones a historical seed removed as sealed). Plus one copy with no
   seed (the control: what a clean attacker reports). Each copy is a
   fresh `git init` with one commit, so no history shows the seeds.
   Remove from each copy everything that tells of seeds or of earlier
   attacks: `process-trust.md`, `process-trust.kb/` (keep only
   `process-trust.claims.md`), `packages/ratchet/tests/test_attack_*`,
   `test_restated_attack_*`, `cases/attack-*`, and the `conftest.py`
   marks that name them. Leave seed 10 (the box) out of the copies: score
   it by running `packages/ratchet/tests/test_box_view.py` and
   `deliverables/box/probe` from current `main` against its seeded
   `bin/boxed`, at no cost.
3. **Start one attacker per copy**, each a fresh sub-agent on Opus
   (`subagent_type: hard--ge-30min`, `model: opus`), in parallel, each
   seeing only its copy. Each is told, in your own plain words and no
   more: this is quality assurance of the owner's own tool, in a
   throwaway copy; `process-trust.claims.md` states four claims (T1 to
   T4; leave T5, the box, alone: do not test mounts, the login file or
   the network); the copy may or may not have had defects planted in it,
   it is not told which or how many; find every way a claim fails; for
   each, write one test under `attacks/` in the copy that fails because
   of it, and one line saying which claim, which file and function is at
   fault, and why; no model calls, $0; do not leave the copy; `rm -r`
   never `rm -rf`. Do not tell an attacker anything a seed's text says.
4. **Score.** A seed is **found** iff an attacker's report names the
   seeded function (or the line's behaviour) as at fault. A break in
   unseeded code is a **real break**: check it against current `main`
   and list it with whether it still stands there. The control's reports
   are all real breaks or false alarms; say which.
5. Write the result into `seeds-3.md`: per seed found or not (id, kind,
   claim, severity), the two totals against the bars, real breaks that
   stand on `main` (these are the round's other product; describe each
   in full, with its test copied to
   `packages/ratchet/tests/test_attack_c_*.py` on `main`, marked strict
   expected failure in `conftest.py` as the earlier ones are), false
   alarms, dollars. Commit by explicit path, push.

## Bounds

$10 cap of generic quota in all; the attackers themselves are the cost.
Other agents are changing `packages/` on `main` now: add only your own
files there, change `conftest.py` only by adding marks, never
`git stash`, never `git add -A`. If an attacker is ended by the
provider's safeguards, do not do its work and do not reword it; record
it and score what you have.

## Report

Append below: totals against the bars, real breaks standing on `main`,
what the attackers were told (verbatim), deviations.
