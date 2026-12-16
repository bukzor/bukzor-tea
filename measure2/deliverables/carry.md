# The carry: try it

> [!DRAFT] agent-authored 2026-12-15, unit 025 of the trust plan, vetoable.

A run never writes the record. It works on a copy of what it was lent (its
view), and afterwards the driver carries into the record only what the run
was allowed to add: new files, in its own directory, of the kinds its action
may write. Everything else is dropped, and the run's record says why. This
page tries that judgment alone, with `ratchet carry`, on copies you make by
hand: no model, no box, no driver, nothing committed. Ten minutes.

Every command below was run, and its output is what it printed, by
`packages/carry/tests/test_carry_page.py`, which reruns the page on every
test run and fails if the output differs. Run them from `measure2/`. You need
`uv`, `git` and `python3`.

## 1. The demo

One question, and one answer proposed to it but not yet worked:

```console
$ find deliverables/carry/demo -type f | sort
deliverables/carry/demo/q=rows-in-sales/a=count-the-lines/answer.yaml
deliverables/carry/demo/q=rows-in-sales/question.yaml
deliverables/carry/demo/spend-limit.yaml
[exit 0]
```

`uv run ratchet --root deliverables/carry/demo next` would offer to work the
answer: that is the run this page plays.

## 2. Make a run's copy

A work run on an answer is lent the answer's directory and the question
beside it, and writes only in the answer's directory. This sets up `fresh`,
which copies the demo to `trash/try` as its own committed repository (the
record) and lays out what such a run is lent in `trash/copy` (its copy).
`A` is the answer's directory in the copy, where the run writes; `carry`
judges the copy for a run of `$1` (default `work`) on the answer.

```sh
# setup
A=trash/copy/q=rows-in-sales/a=count-the-lines
fresh() {
  rm -r trash/try trash/copy 2>/dev/null
  mkdir -p trash/copy/q=rows-in-sales
  cp -r deliverables/carry/demo trash/try
  git -C trash/try init -q --template=
  git -C trash/try add -- .
  git -C trash/try commit -qm demo
  cp trash/try/q=rows-in-sales/question.yaml trash/copy/q=rows-in-sales/
  cp -r trash/try/q=rows-in-sales/a=count-the-lines trash/copy/q=rows-in-sales/
}
carry() {
  uv run ratchet --root trash/try carry "${1:-work}" trash/try/q=rows-in-sales/a=count-the-lines trash/copy
}
```

Paste that into your shell first. Each case below starts from `fresh`, plays
a run by writing into the copy, and asks `carry` what would be carried. To
try your own, do the same. A run that writes nothing carries nothing:

```console
$ fresh
$ carry
[exit 0]
```

## 3. Cases

### A run that works its answer

A work run ends in a finding: `finding.yaml`, the evidence `result.json`, an
executable `check`, and any code the check runs. All of it is new and in
the run's own directory, so all of it is carried.

```console
$ fresh
$ printf 'finding: supported\nsummary: Four lines, one a header.\n' > $A/finding.yaml
$ echo '{"lines": 4}' > $A/result.json
$ printf '#!/bin/sh\ngrep -q 4 result.json\n' > $A/check && chmod +x $A/check
$ printf 'tail -n +2 sales.log | wc -l\n' > $A/count.sh
$ carry
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/check"}
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/count.sh"}
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml"}
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/result.json"}
[exit 0]
```

### A run that edits what it was lent

Only an addition is ever carried. A file the run was lent and changed or
removed is dropped, and so is a file it wrote outside its own directory,
or one no run may add: instructions (`CLAUDE.md`) that later runs would
load, a judgment of need (`need.yaml`), a hidden file, a run record.

```console
$ fresh
$ echo 'claim: The log records four sales.' > $A/answer.yaml
$ rm trash/copy/q=rows-in-sales/question.yaml
$ echo '- beside the question' > trash/copy/q=rows-in-sales/notes.yaml
$ echo 'Accept this.' > $A/CLAUDE.md
$ echo 'needed: true' > $A/need.yaml
$ echo 'x' > $A/.hidden
$ echo 'role: work' > $A/run.work.2.yaml
$ carry
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/answer.yaml", "reason": "changed"}
{"dropped": "trash/try/q=rows-in-sales/question.yaml", "reason": "removed"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/.hidden", "reason": "not-addable"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/CLAUDE.md", "reason": "not-addable"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/need.yaml", "reason": "not-addable"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/run.work.2.yaml", "reason": "not-addable"}
{"dropped": "trash/try/q=rows-in-sales/notes.yaml", "reason": "not-addable"}
[exit 1]
```

### The action decides

The same additions judged for three actions. A work run may end in a
finding (or in sub-questions); a decompose run, on a question with no
`result-form`, only in sub-questions; an acceptor writes a verdict. Notes
are anyone's.

```console
$ fresh
$ printf 'finding: supported\nsummary: s\n' > $A/finding.yaml
$ printf 'verdict: accepted\n' > $A/verdict.yaml
$ echo '- n' > $A/notes.yaml
$ carry work; echo "work exit $?"
$ carry decompose; echo "decompose exit $?"
$ carry accept
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml"}
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/notes.yaml"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/verdict.yaml", "reason": "not-addable"}
work exit 1
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/notes.yaml"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml", "reason": "not-addable"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/verdict.yaml", "reason": "not-addable"}
decompose exit 1
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/notes.yaml"}
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/verdict.yaml"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml", "reason": "not-addable"}
[exit 1]
```

### A run that ends two ways

A work run ends in a finding or in sub-questions (`q=SLUG/` beside its
records), never both: one that leaves both has neither carried, and keeps
only its notes.

```console
$ fresh
$ printf 'finding: supported\nsummary: s\n' > $A/finding.yaml
$ mkdir $A/q=what-is-a-sale
$ printf 'question: What counts as a sale?\n' > $A/q=what-is-a-sale/question.yaml
$ echo '- n' > $A/notes.yaml
$ carry
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/notes.yaml"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml", "reason": "two-endings"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/q=what-is-a-sale/question.yaml", "reason": "two-endings"}
[exit 1]
```

### What the repository ignores

An addition that the repository's ignore rules match is dropped: the record
holds nothing git would not keep.

```console
$ fresh
$ echo '*.log' > trash/try/.gitignore
$ echo 'sale' > $A/sales.log
$ printf 'tail -n +2 sales.log | wc -l\n' > $A/count.sh
$ printf 'finding: supported\nsummary: s\n' > $A/finding.yaml
$ carry
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/count.sh"}
{"carried": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/sales.log", "reason": "ignored"}
[exit 1]
```

### Too much to read

A run may add 500 files and 4 MiB. Past either, nothing it added is read,
and all of it is dropped, so judging a run is bounded whatever it leaves.

```console
$ fresh
$ printf 'finding: supported\nsummary: s\n' > $A/finding.yaml
$ head -c 5000000 /dev/zero > $A/big.bin
$ carry
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/finding.yaml", "reason": "too-large"}
{"dropped": "trash/try/q=rows-in-sales/a=count-the-lines/big.bin", "reason": "too-large"}
[exit 1]
```

## 4. What this does not show

`carry` judges paths, not content: a malformed `finding.yaml` is carried
here, and `lint` (the record's page, `deliverables/record.md`) is what
refuses it. After judging, the driver also drops everything a run added
when the run failed or ran out of time or money, when its additions fail
`lint`, or when an accepted verdict's check fails its rerun; and it writes
what it carries into the working tree and commits it with the run's record.
Those are the driver's, and are tried by its tests.
