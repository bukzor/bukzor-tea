# Does the ledger keep "level" for outputs?

Asked 2026-12-08, by the aide, from the ledger's LEVEL_OUTPUT_NAME, which had
no file here.

**The question.** Your LEVEL_DROPPED ruling answered a question about inputs,
and its words were wider: "'level' as a concept". The ledger still calls a
view and the subscriptions level-outputs, and RECONCILIATION is written in that
word. The Python, the spec and the formal account no longer say it.

**If you say nothing:** the ledger keeps the word, and nobody else uses it.

**Your answer lands in:** the ledger, LEVEL_OUTPUT_NAME.

**Your answer:**

> [!@bukzor] 2026-12-08: "we should remove the obsolete terminology: level (and
> its converse: edge)"

Where the words stand, by the aide (`git grep -w`, 2026-12-08): the ledger
holds most of what is live (124 lines). The Python's code, the spec, the
TypeScript and the formal account do not use them in this sense. The rest are
handoff records, which are history.
