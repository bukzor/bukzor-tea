# The launch: try it

> [!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.

Every worker, a role run of `ratchet drive` or a unit of a sitting's work,
is started and ended by one package, `packages/launch`: the box, the kill
at its bound, the dollar cap, the reminders it is shown as its minutes
pass, its bill, and committing what is kept. A unit is launched with
`uv run unit DIR`: the worker sees measure2 at its real path, writable
over a memory layer that ends with its box, and only DIR is kept. This
page tries the pieces that need no model, then shows the two real units
launched this way. Fifteen minutes, and $0 for sections 1 to 4.

Every command in a `console` block was run, and its output is what it
printed, by `packages/launch/tests/test_launch_page.py`, which reruns the
page on every test run and fails if the output differs. Run them from
`measure2/`. You need `uv`, `git`, `bwrap` and a `claude` login that has
more than 15 minutes left (the box reads only when it expires).

## 1. The command and its table

```console
$ uv run unit --help | grep -A1 '^unit DIR'
unit DIR --model M --minutes N --usd X [--hide PATH ...] [--apply PATCH ...]
         [--keep-changes PATHSPEC ...] [--resume]
[exit 0]
```

What a worker is told, warned of and stopped at, and what the machine
must have left, is one table; changing a level or a reminder's wording is
an edit there and nowhere else:

```console
$ grep -E '^- resource|^  scope' packages/launch/src/launch/bounds.yaml | paste -d ' ' - - | tr -s ' '
- resource: minutes scope: worker
- resource: dollars scope: worker
- resource: dollars scope: tree
- resource: free-metadata scope: machine
- resource: free-bytes scope: machine
- resource: free-entries scope: machine
[exit 0]
```

## 2. The overlay box by hand

This sets up `fresh`, a throwaway repository in `trash/try` with a tree
holding `notes.txt` and a unit directory `u/`, and `box`, which runs a
shell command in `bin/boxed`'s overlay mode as `unit` runs the worker:
the tree at its real path, writable, in memory; `u/` kept.

```sh
# setup
fresh() {
  rm -r trash/try 2>/dev/null
  mkdir -p trash/try/tree/u
  echo host > trash/try/tree/notes.txt
  echo 'Do it.' > trash/try/tree/u/brief.md
  git -C trash/try init -q --template=
  git -C trash/try add -- .
  git -C trash/try commit -qm one
}
box() {
  (cd trash/try/tree/u && BOXED_OVERLAY=1 BOXED_HIDE="${HIDE:-}" \
    "$OLDPWD/bin/boxed" "$OLDPWD/trash/try/tree" . -- bash -c "$1")
}
```

Paste that into your shell first. What the worker writes outside `u/` is
gone when the box ends; what it writes in `u/` stays:

```console
$ fresh
$ box 'echo inner > ../notes.txt; cat ../notes.txt; echo kept > k.txt'
inner
$ cat trash/try/tree/notes.txt trash/try/tree/u/k.txt
host
kept
[exit 0]
```

Git works in the box and speaks of the tree alone; what it writes (here
a commit) is gone too:

```console
$ fresh
$ box 'echo y >> ../notes.txt; git status --short; git -c user.name=w -c user.email=w@w commit -qam two; git log --format=%s'
 M ../notes.txt
two
one
$ git -C trash/try log --format=%s
one
[exit 0]
```

What the launch hides is shown empty, a file as an empty file and a
directory as an empty directory:

```console
$ fresh
$ HIDE=$PWD/trash/try/tree/notes.txt box 'wc -c < ../notes.txt'
0
[exit 0]
```

## 3. The reminder a worker is shown

After each tool call the worker's box runs a hook, which says nothing
until the minutes since its start cross a level of the table, then one
line. Here it is started as if 31 minutes of a 60-minute unit were gone:

```console
$ fresh
$ box 'echo "{\"session_id\": \"s\"}" | /usr/bin/python3 -I ~/.claude/boxed/remind.py --started $(( $(date +%s) - 1890 )) --told 60'
{"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": "32 of 60 minutes used"}}
[exit 0]
```

The harness shows the model that line after the tool's result. In a
real run's transcript it is a `hook_additional_context` entry (section 5).

## 4. What the machine has left

Before `unit`, `ratchet drive` or `cases` launches anything, the
machine rows are read. On this machine's btrfs both of these apply (it
counts no entries, so that row is skipped):

```console
$ uv run python -c 'from pathlib import Path; from launch import bounds; print([r.resource for r in bounds.readings(Path("."))])'
['free-metadata', 'free-bytes']
[exit 0]
```

The numbers, 2026-12-16 15:23 (not rerun; they move):

```text
$ uv run python -c 'from pathlib import Path; from launch import bounds; [print(r.line(), r.level) for r in bounds.readings(Path("."))]'
free-metadata: 13.52 GiB left; a warning below 4.00, a refusal below 1.00 ok
free-bytes: 32.61 GiB left; a warning below 8.00, a refusal below 2.00 ok
```

Below a level the launch says so on stderr, and adds a line to
`transcripts/held-back.jsonl`, as a drive refused as `locked` does; the
tripwires count them (`tripwires.yaml`).

## 5. Real units (a model; not rerun)

A unit is a directory under `units/` holding `brief.md`. The sitting
writes the brief, and types one line; the command prints one JSON line
and commits the directory. The first two, smoke tests on haiku:

```text
$ uv run unit units/2026-12-16-smoke --model haiku --minutes 2 --usd 0.10
{"ended": "done", "minutes": 0.26, "dollars": 0.00333, "kept": ["brief.md", "changes.patch", "count.txt", "report.md"], "changes": {"state": "refused", "why": "no --keep-changes named; left in changes.patch"}, "commit": "0def970c...", ...}
$ uv run unit units/2026-12-16-smoke-reminders --model haiku --minutes 0.4 --usd 0.10
{"ended": "time", "minutes": 0.81, "dollars": 0.1, "kept": ["brief.md", "report.md", "seen.md"], "changes": {"state": "none"}, ...}
```

The second was killed at twice its 0.4 minutes, and its transcript holds
the hook's three reminders. It was charged its cap, $0.10, because the
pricing of a killed run's transcripts read the wrong directory; fixed
since, it prices to $0.0024.

Then a real one, a mutation pass on `packages/box`:

```text
$ uv run unit units/2026-12-16-mutation-box --model haiku --minutes 12 --usd 1.40 --keep-changes packages/box/tests
{"ended": "done", "minutes": 12.09, "dollars": 0.084906, "kept": ["brief.md", "changes.patch", "report.md"], "changes": {"state": "refused", "why": "touches ['measure2/deliverables/launch.md', ...] outside --keep-changes; the whole patch is refused"}, ...}
```

Its patch was refused for files it never wrote: this page, among
others, written on the host while it ran, which its layer showed it. The
launch now leaves out of the patch each file the tree already holds as
the patch would leave it; through that, its one new test file applied,
the suite passed, and it was committed. The pass on `packages/record`,
and both units' findings, are in the report of
`process-trust.kb/2026-12-16-030-one-launch-for-every-worker.md`.

To read a unit's result: its line, then `report.md` and, if it changed
anything outside its directory, `changes.patch`, in `units/NAME/`; the
record of every launch of it is
`transcripts/<measure2>/unit-units-NAME.jsonl`, beside its transcripts.
To continue it: write `units/NAME/message.md` and run the same line with
`--resume`.
