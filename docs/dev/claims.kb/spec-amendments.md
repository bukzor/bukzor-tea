---
label: SPEC_AMENDMENTS
standing: agent
why:
  - ../claims.md
  - findings.md
stale-when: >-
  SPEC.md is edited; each amendment then either has been applied (and is
  deleted) or must be re-checked against the new text.
---

# Spec amendments: edits to SPEC.md that need no decision first

A **spec amendment** is one proposed change to the text of `SPEC.md`:
the sentence as it stands, what is wrong with it, and the replacement.

> [!DRAFT] agent-authored 2026-11-27, vetoable

What is wrong is one of three things:

- the sentence is false, and a finding shows it;
- the sentence is silent where every spike had to choose the same way;
- the sentence is true only of JavaScript, and the library will
  probably also be written in Python.

An amendment holds whatever the decisions come to. An edit that is right
only under one answer to a decision is not an amendment; it lives in that
candidate's file.

Amendments are `standing: agent`: recommendations, vetoable. Nobody but
the user edits `SPEC.md`. Once the user has seen an amendment and the
spec has been edited to match it, the amendment's file is deleted, and
the commit that deletes it names the spec edit.
