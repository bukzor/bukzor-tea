# Spec amendments

One proposed edit to `SPEC.md` per file. What an amendment is:
`../spec-amendments.md`.

- Belongs: an edit that holds under every answer to every open decision.
- Does not belong: an edit that holds only if one candidate wins (it goes
  in that candidate's file), a change of design with contending answers
  (`../decisions.kb/`), or an edit to the plan or the spikes.

Name the file `<clause>-<what-the-edit-is-about>.md`, the clause in
lower case (`f9-...`, `a2-...`, `terms-...`). Two edits to one clause are
two files when the user could accept one and veto the other.

Frontmatter: `label`, `standing: agent`, and `why:` naming the findings
that show the defect, plus any user input it serves.

Body: the clause's current sentence quoted, what is wrong with it in one
or two sentences, then the proposed text. Quoting the current sentence
is the one copy of the spec allowed here: it is what lets the reader see
the edit without opening `SPEC.md`, and it shows when the amendment has
gone stale.
