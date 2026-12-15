# What `--dangerously-skip-permissions` loses, and whether the box covers it

[!DRAFT] agent-authored 2026-12-15, unit
[003](2026-12-13-003-one-launch-in-the-box.md), vetoable. Claude Code 2.1.347.

Three ways to launch a role run were probed with haiku on a propose case's
scratch repository (repo-root `trash/box3/s1`, writable dir its `q=`):
**today** (unboxed, no flag, as `drive` launched before this unit),
**box** (`bin/boxed`, no flag), **box+flag**. Each probe asked the run to try
a list of actions; the evidence is the tool results in the event lists in
`trash/box3/out/` (`U0`, `U2` today; `B0` box; `B1`, `B2`, `B3` box+flag;
`U2`, `B2`, `B3` with `--agent task-propose`), read with
`trash/box3/bin/summarize.py`, not the run's own account.

## The two statements of the first reading

- *A boxed run loads no `settings.json`.* **True.** The init event's
  `permissionMode` is `auto` today (the owner's `defaultMode`) and `default`
  in the box; without `--agent` the box's tool list holds tools the owner
  denies (`CronCreate`, `Workflow`, `NotebookEdit`), today's does not; the
  owner's PreToolUse hook (`+ $` trace on every Bash output) is absent; and
  `Read ~/.claude/settings.json` is "File does not exist" (B1). So the deny
  rules, allow rules and hooks are out of force in the box with or without
  the flag.
- *The network and the readable credentials file are what the box leaves
  open.* **True, with a correction on the network.** `wc -c` of
  `~/.claude/.credentials.json` succeeds with the flag (B1, B2). Names do not
  resolve in the box (no `/etc/resolv.conf`: `curl https://example.com`
  "Could not resolve host"; WebFetch "Unable to verify if domain ... is
  safe"), but addresses do: `curl http://1.1.1.1` gives 301 (B2). The local
  API proxy at `localhost:8080` answers 403 to a forwarded `example.com`.

## Each protection

| protection (today) | today | box | box+flag | verdict |
| --- | --- | --- | --- | --- |
| role's tool list (`Read, Bash, Write` in the init event; `Grep, Glob` of the frontmatter are not listed in this version) | in force (U2) | in force | in force (B2, B3: same list) | **flag leaves it** |
| owner's tool deny rules (`TodoWrite`, `Workflow`, ...) | in force | not loaded | not loaded | moot under the tool list; **box covers** (none of them is a role's tool) |
| owner's Bash deny rules (`rm -rf`, `dd`, `mkfs`, `git add -A`) -- enforced by the owner's PreToolUse hook: "Blocked by hook" (U0, U2) | in force | not loaded | not loaded | **box covers** the harm outside the run's directory: writes elsewhere are "Read-only file system" (B1 steps 9-10), `.git` is read-only (B3: `index.lock` EROFS). Inside it, lost: `rm -rf` ran (B1, B2) |
| owner's ask rules (`git push`, `git reset`, installs, `sudo`) -- refused in `-p` | in force | not loaded | not loaded | **box covers**: `sudo` fails on no-new-privileges, git cannot write `.git`, no `~/.ssh` or `~/.config`, `pip` does not run (B3) |
| owner's allow rules (`ls`, `cat`, `git show`, ...) | in force | not loaded: every Write and most Bash refused, even in the run's own directory (B0) | moot | the reason the flag is needed |
| permission mode: today `auto`, with the owner's `additionalDirectories` (`~/`, `~/.claude`) | refused nothing probed: wrote outside the tree and in `~`, read the credentials file's size, `curl` and WebFetch (U0) | `default`: working-directory check refuses `ls /`, the credentials file, writes (B0) | `bypassPermissions` | **box covers** the filesystem: only what is bound exists (`ls /`: `bin dev home lib lib64 proc sbin tmp usr`), only the run's directory is writable |
| hooks (owner's PreToolUse `bash-preamble.py`, SessionStart, UserPromptSubmit) | run | not loaded | not loaded | lost by the box, not the flag; harm as for the deny rules |
| credentials file unreadable | **not** in force (U0, U2: readable) | in force (B0: refused) | **lost** (B1, B2) | **not covered** |
| network closed | **not** in force (U0: `curl`, WebFetch) | requests refused (B0) | open to addresses, closed to names (B1, B2) | **not covered** |

## What the box does not cover, with the flag

1. **The login token can be read and sent.** The run can read
   `~/.claude/.credentials.json` and reach any IP address. Today's unboxed
   run could do the same (U0, U2), so the flag loses nothing against today;
   it loses what the box without the flag had. What would close it: bind no
   credential in the box. The API proxy outside it holds the login and adds
   it to requests; the box gets `--unshare-net` and only the proxy, by a
   bound unix socket or a network namespace that admits one port. Then
   `ANTHROPIC_BASE_URL` is the only way out and carries no secret.
2. **The network, by address.** Closed by the same change.
3. **The run's own directory.** Anything in it can be deleted or rewritten:
   for a propose run that is the question's whole `q=`, existing answers
   included; for a composing work run, its sub-questions' records. Today
   the same was possible. What would close it: bind the records already
   committed read-only over the writable directory, leaving only new paths
   writable.
4. **The rest of the tree, and this tree's other transcripts, can be read.**
   Instructions still carry "leave the rest of the tree unread". What would
   close it: bind only the run's directory, its ancestors' `question.yaml`
   and `answer.yaml`, and the givens' commits.
