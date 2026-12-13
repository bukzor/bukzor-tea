--- # workaround: anthropics/claude-code#13003
triggers:
    - when: reading or writing a claim
      read: Skill(llm-claims)
    - when: writing, amending or judging a claim file
      read: Skill(llm-claims-kb)
---

# problem-solving-process.kb

What the problem-solving process must be, and why: `design.md` and
`design.kb/`, a claim ledger. A system that implements the process is
built elsewhere and cites these claims; nothing here is that system or
a record of its runs.
