--- # workaround: anthropics/claude-code#13003
triggers:
    - when: reading or writing a claim
      read: Skill(llm-claims)
    - when: writing, amending or judging a claim file
      read: Skill(llm-claims-kb)
---

# claims.kb

Claim ledgers, one per subject. Where a new claim goes is each ledger's
own `CLAUDE.md` to say.
