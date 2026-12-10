# State at the end of the session of 2026-12-10

Rewritten at each session's end. Checked against the tree at 14:20 -06:00.

## Standing

- `recertify measure/formalization.md` passed at c6329cf: 39 of 73 claims
  certified. Not rerun at 5f81968 by this role; its author says it passes.
- `main` is ahead of `origin/main` by 5f81968 and by the commits of this
  role's own record after it. They are unpushed because a push would carry
  5f81968, which is unreviewed.

## Do first

- Review 5f81968, a sub-agent's second pass on checks at commit, made at the
  owner's correction while this role was idle: `pyright` is the command and
  runs basedpyright through the package `basedpyright-as-pyright` and
  `PYRIGHT=basedpyright`; both `test_basedpyright.py` files are deleted;
  `pytest-pyright` is installed with nothing to run. It also edited `.envrc`,
  which is the coordinator's. Read its diff and its report
  (`trash/simple-f11n/briefs/2026-12-10-checks-at-commit.md`, "second
  pass"), rerun `direnv exec . pyright` in both projects and recertify, then
  push, and point `generalized-mvc-boss` at the `.envrc` line. Its report
  says the z3 stub is not black-clean; that was fixed in c6329cf.
- The presentation ledger's commit 6526f9b in bukzor-agent-skills is not
  pushed. Other sessions work there; whether to push is unasked.

## Open, in the plan's order

`../formalization.rebuild.md`, "Route", holds these with their detail.

- FIXED_PRICE_KEEPS_MOVES: its uniqueness and its control are not in the
  foundation; its text says a merge raises the score "by the price", which
  the foundation corrects to bundle - part. A cited label: amend, do not
  rename.
- The countings of names as a parameter of the foundation's score, so that
  `test_properties.py`'s own small model can go.
- The judged pairs stated in the foundation's terms (rules, copies,
  concerns, uses), where PRICE_CONE today prices the scorer's columns. This
  is what would test the principles other than SHOWN against a judge.
- For a proposed pair, forced or undecided by the cone; and which pair to
  have judged next.
- Removal of what nothing needs. The ledger has grown from 49 claims to 73;
  the plan's measure of success says shorter.

## Open, and nobody's yet

- UNTOLD_COUNTS is `?+`: one sub-agent's count, with 19 judgment calls. A
  second count by `untold.rule.md`, blind, would close it.
- Two questions the thesis left: whether a waist is paid once or per
  crossing (CUT_AT_WAIST now says a part once and a use per user needing
  both), and whether a score is of the grouping written or the least over
  regroupings (LEAST_FOR_READER answers for representations; regrouping is
  unmodelled).
- Unmodelled, by `formalization.moves-derived.md`: the width of instances
  nobody asked for; the "checked" degree; cases gone by construction.
- `re-represent/bad-names-as-letters` differs in nothing anyone counts.

## Where the full story is

The transcripts, under
`~/.claude/projects/-home-bukzor-repo-github-com-bukzor-sandbox-sandbox-repo-kb-github-com-bukzor-sandbox-bukzor-tea-git/`:
`b453f57a-04ad-43b7-8fc8-30711cf82b01.jsonl` and the session that continued
it, `2ad0e178-7a60-4ff7-8179-4cd0259fc30d`. The blind pass began under
`~/.claude/projects/-home-bukzor-claude-blind-simpler-formalize-2026-12-10/`.
