# questions/ -- a tree of questions and the answers proposed to them

> [!DRAFT] agent-authored 2026-12-13, 821bd063, vetoable.

Each run here is pointed at one directory and writes its records there.
`q=<slug>/` holds a question; `a=<slug>/` beside `question.yaml` holds an
answer to it; `q=<slug>/` inside an answer holds a sub-question the answer
rests on. Nothing else is a directory here.

- Every record's shape is its schema in
  `../packages/ratchet/src/ratchet/schema/`: `<record>.jsonschema.yaml`
  for `<record>.yaml`. Read the schema of each record before writing it.
- A record is written once and never edited, not even to fix a typo: other
  records and verdicts rest on it as it stood. A record that proves wrong is
  answered by a new record beside it (a new answer, a new question), and the
  old one stays as the evidence.
- A given is something a question or answer rests on and does not itself
  show: a file at a fixed commit, an accepted answer, or a ruling
  (`given.jsonschema.yaml`). Name every one, so that when a given changes
  the records resting on it can be found without reading them.
- Anything you notice that your question did not ask goes in `notes.yaml`
  beside the record it arose at, a sentence each, and is not worked:
  working it is how a bounded run stops ending.
- Write only inside the directory your run was pointed at (a sub-question
  is inside it). The rest of the tree belongs to other runs, and the
  state of every answer is computed from these files.
- Run records (`run.*.yaml`), `need.yaml` and the files at this root are
  written by the driver and the owner, never by a role.
- Prose in a record changes the YAML if it holds `: ` or starts with one of
  `[ { & * # > |`: double-quote it, or use a `>-` block. A verdict:

  ```yaml
  verdict: accepted
  check-exit: 0
  tried:
    - "Reran check from the answer's directory: exit 0, as claimed."
    - "Changed the input so the totals differ: the finding's result changed too."
  evidence: >-
    Both attempts failed to break it: the result follows the input.
  ```
