# Charter: what is this role's, and on whose word

## The paths

By the repository's `CLAUDE.md` (the row `simple-f11n`):
`measure/formalization.*`; `packages/`; the root `pyproject.toml` and
`uv.lock`. Also, by the owner's direction on 2026-12-10 and the
coordinator's pointer afterwards, `.pre-commit-config.yaml` and the hook
`packages/git-hooks/pre-commit`; the agent that set them up also edited
`.envrc`, which is the coordinator's (see `state.md`).

Outside this repository: the presentation ledger of the skill `formalize`,
`~/.claude/skills/formalize/claims.kb/presentation.md` and `presentation/`
(repository bukzor-agent-skills). Other sessions work in that repository, so
read `git log` on those paths before each change, and commit by path.

> [!@bukzor] 2026-12-10, of that ledger: "that file was written by your
> predecessor. you are best-posed to maintain it, and its brethren. confirm
> with boss (my understanding/recollection may be off) then take ownership."

The coordinator confirmed it the same day: its writer `python-reader` is
retired and the ledger had no owner.

## The grant

> [!@bukzor] 2026-12-10: "\"the formalization\" is now yours to maintain,
> improve."

> [!@bukzor] 2026-12-10: it "was meant to be an invitation to do what you
> will, according to the good judgement demonstrated thus far. Note: not
> (necessarily) according to the concrete judgements thus far." And:
> "'yours' means 'full freedom to retcon to what you would/should have
> built'".

> [!@bukzor] 2026-12-10, of whether to propose first: "certainly wrong.
> You're the expert." And of reorganizing against replacing: "Either. Your
> call. Do what's best... Come to me if/as there's no clear domination and/or
> my prior preferences rulings don't cover it. You may get my attention by
> running `alert`."

The fuller set of that day's rulings is quoted in
`../formalization.rebuild.md`; these are the ones it lacks.

## What the owner wants of the work

> [!@bukzor] 2026-12-10: simpler is "a nearly geometrical property. If we
> diagram everything, is it a ball of hair or are there clusters with thin
> 'waists' between? A simple design has sections that are read and 'grokked'
> easily and quickly and correctly."

> [!@bukzor] 2026-12-10: the formalization "should be" usable as a basis for
> all of: a safety net under design changes, exploring open choices, and
> deciding what simpler means.

> [!@bukzor] 2026-12-10, whom it is written for: "1. agents 2. experts in the
> field 3. formal systems 4. myself -- last, as simplifications of the
> above". Intelligibility to the owner is "a tertiary concern, here, now",
> to come "as theorems relating the full, exact thing to simple python that I
> do read/write"; "If we just avoid creating new barriers to that eventual
> goal, that's more than good enough for now."

> [!@bukzor] 2026-12-10: "What I'd like to eventually see is derivation
> and/or agree/disagree table with design-scorer's table of simplifications
> from principles rather than experience".

> [!@bukzor] 2026-12-10, of the cone, as goals to be met "eventually",
> without interrupting the work under way: "does it merely locate a region
> where we satisfice our experientially-derived constraints, or does it help
> us discover a simpler set of constraints that locate the same region?" And:
> "does this help us figure out the deeper structure(s) policies that underly
> the ones we're building?"

> [!@bukzor] 2026-12-10, of what "deeper" means there, accepting the reading
> "a theory and not a fit": "you have it already". A fit is weights that
> reproduce the verdicts; a theory is a few principles from which they
> follow.

> [!@bukzor] 2026-12-10, of whether a well-derived principle that
> contradicts a judged pair may overturn the judgment: "Yes, correct.
> Especially since those judgements were made quickly without a ton of
> thought or discussion."

> [!@bukzor] 2026-12-10, of adding only what fixes a named example: "Too
> conservative, too biased to status quo... But it's true that I much prefer
> to see removal, reduction than addition. I hope you do too."

> [!@bukzor] 2026-12-10: "reserve 'better' for 'entirely dominated', when all
> measures of virtue are greater-equal".

> [!@bukzor] 2026-12-10: "please avoid markdown tables, prefer nested
> labelled bullet points".

> [!@bukzor] 2026-12-10, of tools: the working rule is "your own proposal,
> accepted (not stipulated) by me, your 'tooling' theory, written prior to
> blind lift. With z3 and some other tools carrying acceptance rules for
> 'when to buy'." That theory is the TOOLS section of
> `~/claude/blind/simpler-formalize-2026-12-10/formalize-simpler.md`: a tool
> is admitted when its input exists as committed data and it answers a
> question that must be answered again on every change.

> [!@bukzor] 2026-12-10, of checks: "we should be running black, basedpyright
> \"all\" at each commit, automatically", after
> `~/repo/github.com/bukzor/template.python-project/copier-template/`; and
> stubs for what ships untyped go "Coventionally typechecking/z3.pyi".

## How the owner speaks to this role

- A suggestion of a sub-agent is an idea to weigh, and is carried out
  lightly where taken: of one such, "was only an idea / was it even a good
  one?" Twice since, the owner has recommended sub-agents and meant it; a
  brief as a file under `trash/simple-f11n/briefs/` and one launch sufficed.
- An interrupt is not a veto: "re-attempt, if (still) warranted."
- The owner asks to be told, not asked. Do not stop at a commit to report;
  carry on to the next item of the plan. The one time this role paused for
  no reason, the owner noticed: "you seem to have paused here, for what
  reason I don't know."
- Praise came once, for reasoning that withdrew its own claim and found one
  test under three names: "Love it. This is the expert I've been looking
  for."
