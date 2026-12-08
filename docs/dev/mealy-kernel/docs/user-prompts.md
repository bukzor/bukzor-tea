Below is a record of the user prompts that elicited this work. Deviations are
indicated in {{mustache brackets}}.

These prompts were used first with sonnet:medium model, then re-applied with a
fable:high model.

---

Tell me all about "Mealy machine."

---

Can mealy be implemented in terms of a more basic machine?

If so, what's the limit of that?

When thinking about compiling to efficient real world applications, are there
any serious impediments? If so, do they have standard mitigations?

---

If I want just a handful of elements that will enable me to do the myriad
experiments that are mentioned, suggested above, what would you choose? Such
that I can "build up" the other elements from my basic elements while retaining
ease of formal reasoning (thereby enabling automatic optimization, later)

---

How well would this plan fare on lean4, alloy, tlc (tla+)? Would you modify it?
per platform?

---

Is there any other system+activity that's "worth doing" but not already covered?
Do any dominate another?

---

if I want to focus on just one thing, it sounds like lean4 with property testing
is the best ROI

---

a sketch that gives a concrete floor for the rest would be
helpful{{sonnet:, yes}}

it doesn't need to compile successfully; to-dos and "sorry"s are fine, for this;
the skeleton, not the muscles are what's important

---

what's a good package/module factorization for this, that "leaves room" for
future developments while encouragaing against a monolithic Frankenstein. note:
i'm not familiar with lean4 idioms; use what's best not what my wording
indicates.

---

i've saved {{module name}}.lean and {{fable:docs/}}project-factorization.md
(containing the immediately-above agent turn) to a git repo. Please write a
CLAUDE.md (and other docs) that properly contextualizes them.

Suggested "other docs":

1. docs/decisions.md: one file, with one entry per decision
2. docs/background.md: the theory, written as reference.
3. docs/laws.md: a catalog
4. docs/tooling.md: the tool landscape and dominance ranking.

---

{{2026-12-08, to the session `python-rationalize`, of the principles ledger it
had just written for the Python, `/python/docs/dev/claims.kb/design.md`. It
elicited `docs/principles.md` and working rules 10 to 13.}}

I want you to carry (the carriable parts) to the lean4 design process. please
ask boss for license to those files, then review/amend them
