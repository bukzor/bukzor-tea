---
term: ledger
formal: [claim ledger]
checked-at: 80586fd
cites:
  - measure/formalization.md
  - measure/claims.md
  - measure/simpler.md
---

# Ledger

A file of claims, each with a short capital label and the claims it rests
on. Three matter here: `measure/simpler.md` (what "simpler" must mean),
`measure/claims.md` (the scorer's design) and `measure/formalization.md`
(a model that checks them). A mark after a label says how the claim stands
in its ledger: `!` the owner's words, `+` signed by an agent, `?` still
open. A claim with a test of its name is rerun by `recertify`.
