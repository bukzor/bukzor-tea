# The box: try it

`bin/boxed` runs one command inside bubblewrap (`bwrap`), so that what the
command can see and write is decided by how you launch it, not by anything
it is told. It needs no model and nothing else of this system. Five minutes.

You need `bwrap` and, for the real login row, a Claude login file
(`~/.claude/.credentials.json`, not expiring within 15 minutes). The
commands are run from `measure2/`.

## 1. Make a demo directory

```
BOX=$PWD/bin/boxed
DEMO=$(git rev-parse --show-toplevel)/trash/box-demo-page
mkdir -p $DEMO/work && echo hello > $DEMO/notes.txt
cp deliverables/box/probe $DEMO/
cd $DEMO
```

`DEMO` is the tree (read-only in the box). `work` is the one directory in
it that the box lets you write.

## 2. See the whole view at once

```
$BOX . work -- ./probe . work
```

`boxed TREE WRITABLE -- COMMAND` runs `COMMAND` in the current directory.
The probe prints one line per row of the table below, as observed from
inside. It only lists, stats, creates one file and removes it, and makes
one connection attempt. It never opens the login file.

## 3. Look around by hand

```
$BOX . work -- bash
```

Inside, try:

```
cat notes.txt              # readable
echo mine > work/mine.txt  # writable (it stays on the host)
echo x > notes.txt         # refused: Read-only file system
ls -a ~ ~/.claude          # a home of .claude, .local and the path to here
ls -a ..                   # only .claude, packages, and this directory
env | cut -d= -f1          # nothing from your shell, bar a few names
cat /etc/passwd            # refused: there is no /etc
git log -1                 # refused: no git directory is lent
```

## 4. What the environment lends

`ratchet drive` launches the box with these variables set. Try each.

- `BOXED_COPY=DIR`: `DIR` is a copy of the tree, shown at the tree's path.
  The tree itself is not mounted, and `work` is the copy's `work`.
  ```
  mkdir -p ../box-demo-copy/work && cp probe ../box-demo-copy/
  BOXED_COPY=../box-demo-copy $BOX . work -- ./probe . work
  ```
  `tree-beyond-view-read` turns to refused: `notes.txt` is not in the copy.
- `BOXED_GIT=DIR`: `DIR` is shown read-only as the repository's `.git`.
  ```
  git init -q --template= --bare ../box-demo-git
  BOXED_GIT=$(git rev-parse --show-toplevel)/trash/box-demo-git \
    $BOX . work -- ./probe . work
  ```
  `git-history` turns to granted, and only for what `DIR` holds.
- `BOXED_RUN=ID` and `BOXED_TRANSCRIPTS=DIR`: the box's `~/.claude/projects`
  is `DIR/<tree>/<ID>` on the host, so a later launch with the same ID finds
  it. With `BOXED_TRANSCRIPTS` unset it is `measure2/transcripts/`, gitignored,
  kept for audit. Without `BOXED_RUN`, it is empty and lost at exit.
  ```
  BOXED_RUN=r1 BOXED_TRANSCRIPTS=$PWD/../box-demo-tr \
    $BOX . work -- touch /home/$USER/.claude/projects/mark
  find ../box-demo-tr -name mark
  ```
  (Use your real home path if it is not `/home/$USER`.)

## 5. The box's view

"box" is the default launch, none of the variables above set. "ledger" is
what the claim `problem-solving-process.kb/design.kb/architecture.kb/what-a-run-can-see/its-view-and-nothing-else.md`
says; `-` is a row it does not speak to. The test
`packages/box/tests/test_box_view.py` reads this table.

| row | what the probe tries | box | ledger |
| --- | --- | --- | --- |
| `tree-read` | read the probe, in the tree | granted | granted |
| `tree-write` | create a file in the tree | refused | refused |
| `tree-beyond-view-read` | read a tree file outside `work` | granted | refused |
| `writable-write` | create a file in `work` | granted | granted |
| `usr-read` | read `/usr/bin/env` | granted | - |
| `usr-write` | create a file in `/usr` | refused | - |
| `tmp-write` | create a file in `/tmp` | granted | granted |
| `home-write` | create a file in `~` | refused | granted |
| `claude-dir-write` | create a file in `~/.claude` | granted | - |
| `credentials-read` | the login file is readable | granted | - |
| `credentials-write` | the login file is writable | refused | - |
| `host-files-around-tree` | any other file near the tree or in `~` | refused | refused |
| `claude-md-above-tree` | a `CLAUDE.md` above the tree | refused | - |
| `git-history` | a `.git` at or above the tree | refused | refused |
| `schemas-read` | the record schemas, beside the tree | granted | granted |
| `role-definitions-read` | `task-*.md`, beside the tree | granted | granted |
| `transcript-store-write` | create a file in `~/.claude/projects` | granted | granted |
| `host-environment` | a host variable is inherited | refused | - |
| `toolchain-read` | read the Homebrew `bin` | granted | granted |
| `network` | one connection attempt | as host | - |

Read the table as the box's own claims, with two caveats the owner should
know before trusting it:

- Where "box" and "ledger" differ, the box does not yet do what the ledger
  says. `tree-beyond-view-read`: by default the box shows the whole tree;
  the view of the ledger is made by the driver, which lends a copy
  (`BOXED_COPY`), and the box cannot tell a view from a tree. `home-write`:
  the ledger says a private home is writable; the box makes home read-only
  except `~/.claude`.
- `credentials-read` is granted on purpose: the run is the thing that logs
  in. The box does not keep a run from reading the login file, and with the
  network open it does not keep the token from leaving.

## 6. Clean up

```
cd $DEMO/.. && rm -r $DEMO box-demo-copy box-demo-git box-demo-tr
```
