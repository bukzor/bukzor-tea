# The record: try it

> [!DRAFT] agent-authored 2026-12-15, unit 019 of the trust plan, vetoable.

The record is a tree of `q=SLUG/` (question) and `a=SLUG/` (answer)
directories of small YAML files, its schemas, and the commands that only
read it. It needs no model, no box and no driver. This page is ten minutes:
read a small tree, ask it three questions, then break it six or so ways and
see what it says. Nothing here costs anything, and nothing writes to the
demo.

Every command below was run, and its output is what it printed, by
`packages/record/tests/test_record_demo.py`, which reruns the page on every
test run and fails if the output differs. Run them from `measure2/`. You need
`uv`, `git` and `python3`.

## 1. Read the tree

The demo is invented for the purpose: one question, two answers.

```console
$ find deliverables/record/demo -type f | sort
deliverables/record/demo/q=is-221-prime/a=composite-by-a-named-divisor/answer.yaml
deliverables/record/demo/q=is-221-prime/a=composite-by-a-named-divisor/q=does-13-divide-221/question.yaml
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/answer.yaml
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/check
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/finding.yaml
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/result.json
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/run.accept.1.yaml
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/run.work.1.yaml
deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division/verdict.yaml
deliverables/record/demo/q=is-221-prime/question.yaml
deliverables/record/demo/q=is-221-prime/run.propose.1.yaml
deliverables/record/demo/spend-limit.yaml
[exit 0]
```

- `q=is-221-prime/question.yaml`: the question, what a result looks like
  (`result-form`) and what it takes as settled (`givens`; here one invented
  `ruling`). Schema: `packages/record/src/record/schema/question.jsonschema.yaml`.
  The other schemas sit beside it, one per file name.
- `a=prime-by-trial-division/`: an answer that was worked and judged.
  `answer.yaml` is the claim and how to test it. `finding.yaml` says
  `supported` or `refuted` (here refuted: 221 is not prime), with
  `result.json` as the evidence and an executable `check` that exits 0 iff the
  finding follows. `verdict.yaml` is a second agent's attempt to break the
  finding, and `accepted` means it failed to. `run.work.1.yaml` and
  `run.accept.1.yaml` record who did each; they must be different agents.
- `a=composite-by-a-named-divisor/`: an answer not yet worked. It has no
  finding but a sub-question beneath it, `q=does-13-divide-221/`, still open.
- `q=is-221-prime/run.propose.1.yaml`: the run that proposed the answers.
- `spend-limit.yaml`: the limit in force, at the root.

Records are written once and never edited. A directory's state is not stored
anywhere: it is computed from what is there. Ask:

```console
$ uv run ratchet --root deliverables/record/demo status
{"path": "deliverables/record/demo/q=is-221-prime", "state": "open"}
{"path": "deliverables/record/demo/q=is-221-prime/a=composite-by-a-named-divisor", "state": "decomposed"}
{"path": "deliverables/record/demo/q=is-221-prime/a=composite-by-a-named-divisor/q=does-13-divide-221", "state": "open"}
{"path": "deliverables/record/demo/q=is-221-prime/a=prime-by-trial-division", "state": "fails"}
[exit 0]
```

The first answer `fails` (accepted, finding refuted), so it does not answer
the question, which stays `open`. The second is `decomposed`: waiting on its
sub-question.

```console
$ uv run ratchet --root deliverables/record/demo next
{"action": "propose", "role": "propose", "path": "deliverables/record/demo/q=is-221-prime/a=composite-by-a-named-divisor/q=does-13-divide-221"}
[exit 0]
```

`next` lists the actions ready, nearest to done first. Only the open
sub-question has none under way, so it is to be proposed an answer. Had the
first answer held, the question would be answered and `next` would say
nothing beneath it.

```console
$ uv run ratchet --root deliverables/record/demo lint
[exit 0]
```

`lint` prints one line per problem and exits 1 if any. None here. One more
read-only command:

```console
$ uv run ratchet --root deliverables/record/demo spend
{"unit": "tokens", "limit": 100000, "spent": 25000, "remaining": 75000, "tokens": 25000, "dollars": 0, "uncosted": 3}
[exit 0]
```

`ratchet` reads the tree as committed at `HEAD`, never the working tree: an
edit you have not committed is invisible to it. That shapes how to break it.

## 2. Break it

Work on a scratch copy, never on the demo. This sets up two helpers: `fresh`
copies the demo to `trash/try` as its own committed repository, and `snap`
commits what you changed there.

```sh
# setup
Q=trash/try/q=is-221-prime
A=$Q/a=prime-by-trial-division
B=$Q/a=composite-by-a-named-divisor
fresh() {
  rm -r trash/try 2>/dev/null
  mkdir -p trash
  cp -r deliverables/record/demo trash/try
  git -C trash/try init -q --template=
  git -C trash/try add -- .
  git -C trash/try commit -qm demo
}
snap() { git -C trash/try add -- . && git -C trash/try commit -qm "$1"; }
```

Paste that into your shell first. Each break below starts from `fresh`, makes
one change, commits it with `snap`, and asks. To try your own, do the same.
`lint` prints one JSON line per problem and exits 1 if there are any.

### A verdict `accepted` with a failed check

A verdict `accepted` requires `check-exit: 0`, since a check exits 0 iff its
finding follows. One that says otherwise contradicts itself, and `lint`
names the file and the field. `status` shows what follows: a verdict that
breaks its schema counts as absent, so the answer drops from `fails` back to
`worked`, and `next` would ask for a new accept run.

```console
$ fresh
$ sed -i 's/^check-exit: 0/check-exit: 1/' $A/verdict.yaml
$ snap 'accepted, check failed'
$ uv run ratchet --root trash/try lint; echo "lint exit $?"
$ uv run ratchet --root trash/try status
{"path": "trash/try/q=is-221-prime/a=prime-by-trial-division/verdict.yaml", "rule": "record", "error": "$['check-exit']: 0 was expected"}
lint exit 1
{"path": "trash/try/q=is-221-prime", "state": "open"}
{"path": "trash/try/q=is-221-prime/a=composite-by-a-named-divisor", "state": "decomposed"}
{"path": "trash/try/q=is-221-prime/a=composite-by-a-named-divisor/q=does-13-divide-221", "state": "open"}
{"path": "trash/try/q=is-221-prime/a=prime-by-trial-division", "state": "worked"}
[exit 0]
```

### A given with no commit

A given is one of three shapes: a file at a fixed commit (`path` and
`commit`), an accepted answer (`answer`), or a ruling (`ruling`, `by`, `at`).
A `path` alone is none of them, so it matches no shape.

```console
$ fresh
$ printf '  - path: README.md\n' >> $Q/question.yaml
$ snap 'given without commit'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/question.yaml", "rule": "record", "error": "$.givens[1]: {'path': 'README.md'} is not valid under any of the given schemas"}
[exit 1]
```

### A given at a commit the repository does not have

A well-formed file given is checked against git: the commit must hold the
file. This is the one rule that reads the repository, here the scratch
one, which has no such commit. (Write the commit as `abcdef0`, not
`0000000`: YAML reads an all-digit commit as a number, and it then fails the
schema as above.)

```console
$ fresh
$ printf '  - path: README.md\n    commit: abcdef0\n' >> $Q/question.yaml
$ snap 'given at a missing commit'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime", "rule": "givens", "error": "given abcdef0:README.md is not in the repository"}
[exit 1]
```

### A given pinned to a ref

A commit is a hex object id, never a ref: `HEAD` would name something else
tomorrow. Two rules say so, the schema and the lookup.

```console
$ fresh
$ printf '  - path: README.md\n    commit: HEAD\n' >> $Q/question.yaml
$ snap 'given at HEAD'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/question.yaml", "rule": "record", "error": "$.givens[1]: {'path': 'README.md', 'commit': 'HEAD'} is not valid under any of the given schemas"}
{"path": "trash/try/q=is-221-prime", "rule": "givens", "error": "given HEAD:README.md is not in the repository"}
[exit 1]
```

### A finding and sub-questions together

A finding means the answer is worked; sub-questions mean it is waiting on
them. An answer with both must have every sub-question answered first, and
this one's is open. (An answer that ends with a finding and sub-questions
at once is also refused by the driver, which this page does not run.)

```console
$ fresh
$ cp $A/finding.yaml $A/check $A/result.json $B/
$ snap 'a finding beside an open sub-question'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/a=composite-by-a-named-divisor", "rule": "underdefined", "error": "has a finding while its sub-question q=does-13-divide-221 is open"}
[exit 1]
```

### A missing required field

Every field a schema lists as required must be there, `givens` too: an
empty list `givens: []` says nothing is taken as settled, and leaving it out
says nothing at all.

```console
$ fresh
$ sed -i '/^givens:/d' $B/answer.yaml
$ snap 'no givens'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/a=composite-by-a-named-divisor/answer.yaml", "rule": "record", "error": "$: 'givens' is a required property"}
[exit 1]
```

### A name nobody may add

A `q=` directory holds the records of a question and its proposals' runs,
and an `a=` directory the records of an answer and its work and accept runs.
A work run beside a question is in the wrong place, and no schema covers it.
(A file whose name is none of the records' is not ratchet's and is let
alone: the code a check runs, a `CLAUDE.md`.)

```console
$ fresh
$ cp $A/run.work.1.yaml $Q/run.work.1.yaml
$ snap 'a work run beside a question'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/run.work.1.yaml", "rule": "record", "error": "not a record a q= directory holds"}
[exit 1]
```

### A key nobody may add

Schemas refuse keys they do not list, so a record cannot grow fields
that nothing reads.

```console
$ fresh
$ printf 'confidence: high\n' >> $Q/question.yaml
$ snap 'an extra key'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/question.yaml", "rule": "record", "error": "$: Additional properties are not allowed ('confidence' was unexpected)"}
[exit 1]
```

### One agent worked and accepted

The agent that worked an answer may not accept it. The two runs' `agent`
fields are compared; this one's are the same.

```console
$ fresh
$ sed -i 's/demo-acceptor/demo-worker/' $A/run.accept.1.yaml
$ snap 'one agent in both roles'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/a=prime-by-trial-division", "rule": "verdict-runs", "error": "agent 'demo-worker' both worked and accepted"}
[exit 1]
```

### An answer inside an answer

`q=` and `a=` alternate from the root: an answer is beneath a question, a
sub-question beneath an answer, and never two of a kind in a row.

```console
$ fresh
$ mkdir $A/a=nested
$ cp $B/answer.yaml $A/a=nested/
$ snap 'an answer beneath an answer'
$ uv run ratchet --root trash/try lint
{"path": "trash/try/q=is-221-prime/a=prime-by-trial-division/a=nested", "rule": "shape", "error": "a a= directory inside a a directory"}
[exit 1]
```

## 3. What lint does not catch

Each of these leaves `lint` clean. The last is caught by another command; the
rest are not, and say what the record's trust rests on besides `lint`.


### An accepted verdict whose check does not hold

`lint` reads records, and never runs a `check`. A verdict that claims
`check-exit: 0` for a check that fails is a lie `lint` cannot see. Running the
check shows it. (`ratchet checks` reruns every check boxed and exits 1 on
such a disagreement; it needs the box, so it is not shown here.)

```console
$ fresh
$ printf '#!/bin/sh\nexit 1\n' > $A/check
$ snap 'a check that fails'
$ uv run ratchet --root trash/try lint; echo "lint exit $?"
$ (cd $A && ./check); echo "check exit $?"
lint exit 0
check exit 1
[exit 0]
```

### A `need.yaml` anyone typed

`need.yaml` is the owner's judgment, written by the owner or a surrogate and
never by a role. Nothing in the record says who typed it: it passes the
schema, and `lint` takes it. What keeps a role from writing one is the driver,
which carries only the additions a role's action may make.

```console
$ fresh
$ printf 'needed: true\nby: owner\nwords: |\n  I never said this.\nat: "2026-12-15"\n' > $Q/need.yaml
$ snap 'a need nobody judged'
$ uv run ratchet --root trash/try lint
[exit 0]
```

### An edit nobody committed

`ratchet` reads `HEAD`, not the working tree. An edit not yet committed is
invisible to every command: here `lint` is clean after the same edit that
break 1 made, because it is not in a commit yet.

```console
$ fresh
$ sed -i 's/^check-exit: 0/check-exit: 1/' $A/verdict.yaml
$ uv run ratchet --root trash/try lint
[exit 0]
```

### A record rewritten after the fact

A record is written once and never edited, and `lint` does not check the
history: the rewritten question is valid. `edits-after-acceptance` reads
git for every change other than an addition to a record, and exits 1 on any
(the commit hash is replaced here, as it differs each run). It rests on git:
whoever can rewrite history can hide it.

```console
$ fresh
$ sed -i 's/Is 221/Is 222/' $Q/question.yaml
$ snap 'rewrite the question'
$ uv run ratchet --root trash/try lint; echo "lint exit $?"
$ set -o pipefail
$ uv run ratchet --root trash/try edits-after-acceptance | sed -E 's/[0-9a-f]{40}/<commit>/'
lint exit 0
{"commit": "<commit>", "status": "M", "path": "trash/try/q=is-221-prime/question.yaml"}
[exit 1]
```

