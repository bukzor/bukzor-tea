# Unit 028: can a unit of work be launched the way a role run is?

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`; make no clone or copy of the repository on disk. Write only
this file's report section and, if you need files, under
`process-trust.kb/028/`. No change to `bin/boxed` or `packages/`: this
unit finds out; it builds nothing. Never read under `measure/`.

## The policy being probed (the sitting's draft, 2026-12-16)

The owner: "I'd like to avoid creating things that "need" deletion" and,
of a rule that asked the worker to choose where its scratch lives:
"that's too much responsibility for a haiku agent ... instead, devise a
unconditional policy/process", and "I'd like to not lean that hard on
"instruction", if we can help it."

The draft: every worker (a role run, or a build, test or attack unit) is
launched in the box, told only: "You may change anything you can see.
Only what is in your directory when you stop is kept." The box shows the
tree writable; writes outside the worker's directory land in memory and
end with the process; the launcher commits the directory afterwards.
`ratchet drive` already launches role runs through `bin/boxed` with a
view, a writable directory, a kill, a cap and a bill.

## Find out, by trying, each with the exact command and its output

1. `bwrap --version`, and whether this machine's bwrap can put a
   memory-backed writable layer over a read-only directory at the same
   path (`--overlay-src` with `--tmp-overlay`, or whatever it has).
   Try it on a small directory under the box's `/tmp`-like space or on
   `deliverables/record/demo`: write inside, exit, show the host
   unchanged. If bwrap cannot: time a plain copy of `measure2/` without
   `.venv`, `trash` and caches into `/dev/shm` (count files, seconds,
   bytes), then remove it.
2. With such a layer over the whole of `measure2/` and one real
   directory bound writable through it: edit a source file under
   `packages/`, run one small test file with the tree's own `.venv`
   (bound read-only) and show the test saw the edit; exit; show the
   host's file unchanged and the writable directory's new file present.
3. The full suite inside such a box: `uv run pytest packages -q` (or the
   venv's pytest directly if `uv` wants to write). Say what fails and
   why: the box's own tests nest bwrap in bwrap; some tests want git
   config, a home, the network. Count, do not fix.
4. One headless worker launched as the driver launches a role run, but
   as a unit: `claude -p` through `bin/boxed`, on the cheapest model,
   with a trivial job ("write the number of Python files under packages
   to `count.txt` in your directory"), a `--max-budget-usd` of 0.25, and
   the transcript where `bin/boxed` puts it. Report: what it cost and
   how you read that; what it was told about its working directory;
   whether a second launch can resume the first; how the launcher learns
   it finished. Under $1 in all.
5. What a unit needs that a role run does not, from reading
   `packages/drive` and `bin/boxed`: a wider view, a longer bound, the
   test suite, anything else. A list, each with how hard.

6. Reminders as it spends. The owner, 2026-12-16: "Is there any (easy,
   cheap) way to devise "system reminders" sent to boxed agent as it
   spends?" The sitting's guess, to test and not to trust: a
   `PostToolUse` hook, given to the boxed `claude` by `--settings FILE`
   (the box loads no user settings), whose script reads how long the run
   has gone (a start time the launcher passes in the environment) and
   what it has spent (the hook's input names the transcript; sum its
   usage), and at fixed fractions of the told budget prints JSON with
   `hookSpecificOutput.additionalContext`, which the model is shown.
   Check against the real documentation (`claude --help`, and the
   `claude-code-guide` knowledge if you can reach it) which hook events
   and output fields exist in the installed version. Then try it: a
   boxed haiku run with a job of a dozen tool calls and a hook that
   says, once, after the third tool call, "REMINDER-7Q: a third of your
   time is gone"; show from the transcript that the model was shown it,
   and how it appears to the model. Say what does not work (a run that
   makes no tool calls gets no reminder; anything else). Do not design
   the intervals or the wording: that is left open.

## Report

Append below: for 1 to 4 and 6, works / does not / works with this change;
the list of 5; your estimate of the smallest change that would let the
sitting launch its units this way; dollars. Leave nothing behind: say
what you created outside this directory and that it is gone.

## Final report (unit 028, 2026-12-16)

Status: done. Probe scripts and outputs are in `028/`: `overlay-box.sh` (bwrap
overlay launcher; `WITH_GIT=1` adds the repo's `.git` read-only), `hook.sh`,
`settings.json`, `hook-calls.txt`, `run-a2.json` (the resume's result events).
`bin/boxed` and `packages/` are unchanged. All tried by hand, no tree driven.

1. **Works.** `bubblewrap 0.11.2`. `bwrap ... --overlay-src $D --tmp-overlay $D` on
   `deliverables/record/demo`: inside, wrote `NEWFILE` and appended to
   `spend-limit.yaml` and saw both; after exit `ls` and `git status` showed the
   host unchanged. No `/dev/shm` copy needed.
2. **Works.** `--overlay-src measure2 --tmp-overlay measure2` plus `--bind W W`
   for one directory; `.venv` used as is (its python is under `~/.local/share/uv`,
   bound ro; Homebrew prefix bound ro). Appended `EDIT_PROBE = 42` to
   `packages/record/src/record/isolated_git.py`; a test file written into W
   asserting it passed (`5 passed`, with `test_isolated_git.py`). After exit the
   host's md5 of the source was unchanged and W held the test file (plus its
   `__pycache__`). Needs `GIT_DISCOVERY_ACROSS_FILESYSTEM=1` (overlay is its own
   filesystem) or every `git -C` in the tests fails; needs the repo `.git`
   bound for tests that read history.
3. **Works with caveats.** `.venv/bin/python -m pytest packages -q` in that box:
   `4 failed, 635 passed, 80 skipped, 18 xfailed in 53 s`. Skips (45 + 3 + 2 and
   more of the same kind): "no bwrap, claude or Homebrew prefix here", "credentials
   absent": the box has no bwrap or claude, so nothing nests. The 4 failures are
   tests that run a `check` through `bin/boxed` (`test_checks.py` x2,
   `test_attack_b_moving_given.py`, one `test_carry_page.py` case): `boxed: no
   claude on PATH`. Both are the missing nested box, not the overlay. `uv run`
   not needed: the venv's python worked. The suite's own temp (`/tmp`) is the
   box's tmpfs; the store check was skipped ("no store").
4. **Works.** `bin/boxed M M/process-trust.kb/028/unit -- claude -p
   --dangerously-skip-permissions --verbose --model haiku --max-budget-usd 0.25
   --output-format json PROMPT < /dev/null`, `BOXED_RUN=028-a`: 14 s, 6 turns,
   `count.txt` = `103` in the writable dir (matches `find packages -name '*.py'`).
   Cost `total_cost_usd` 0.00560 (read straight from the `result` event, as
   `drive.bill_of` does). Told about its cwd: only the harness's `cwd` field
   (the unit dir) and `measure2/CLAUDE.md` and `process-trust.kb/CLAUDE.md`
   (loaded because the dir is below them); nothing says the tree is read-only.
   It looked for `packages` in its own dir, failed, searched the tree, found it:
   a unit sees the whole tree, so "your directory" must be said. Resume: same
   `BOXED_RUN`, `--resume SESSION` answered "103", cost 0.00583; a different
   `BOXED_RUN` got "No conversation found". The launcher learns it finished by
   the process exit plus the `result` event (`subtype`, `is_error`,
   `total_cost_usd`), as `drive.launched` does.
5. **What a unit needs that a role run does not** (reading `bin/boxed`,
   `drive.box`, `drive.launched`):
   - Whole-tree overlay with one writable directory (not a copy of a *view*):
     `bin/boxed` binds the tree ro and W rw, or a `BOXED_COPY`; a memory layer
     is a new mode (`--overlay-src`/`--tmp-overlay`): easy, ~5 lines.
   - A wider view: roles see a *view* (`view.view`) hiding held-out files; a unit
     sees all of measure2: easy if overlay is of the real tree; the view is the
     hard-to-keep-secret part, so units must not be run beside held-out data.
   - `.venv`, Homebrew and `~/.local/share/uv` bound (python, uv): easy (3 binds).
   - `/dev/shm` or `/tmp` large enough for pytest temps: easy.
   - Git: repo `.git` ro (or `BOXED_GIT`), `GIT_DISCOVERY_ACROSS_FILESYSTEM=1`
     (boxed sets it only with `BOXED_COPY`): easy.
   - A real `claude` and bwrap inside the box for the nested tests (45+ skips,
     4 fails): bind bwrap and the login, and allow nested user namespaces:
     medium; or accept the skips.
   - A longer bound: `BOUND` times `budget-minutes` comes from the question's
     record; a unit has no question, so the launcher needs its own deadline and
     cap: easy (`run_until`, `cap_args` already take them), plus the 300 s
     tool limit does not apply there.
   - Commit of W afterwards by the launcher, and the transcripts removed
     (`box.boxed.tidy` is per run store): easy.
   - Env: `bin/boxed` uses `--clearenv`; anything the launcher sets (e.g. a start
     time) must be added with `--setenv` or put in the settings file: easy.
   - Login expiry guard refuses within 15 min of expiry and the login is ro:
     a unit longer than that window needs the same care: medium.
6. **Works** (one thing to change for the clock). Installed `claude 2.1.350`: hook
   events in the binary include `PreToolUse`, `PostToolUse`, `PostToolBatch`,
   `UserPromptSubmit`, `SessionStart`, `Stop`, `SubagentStop`, `PermissionRequest`;
   output field `hookSpecificOutput.additionalContext` exists (the binary's own
   text: "Return additionalContext via hookSpecificOutput"). `--settings FILE`
   loaded in the box. A haiku run making 10 Bash calls: the hook ran on each; the
   hook input's keys are `transcript_path, session_id, duration_ms, context_window,
   tool_name, ...` (`hook-calls.txt`); summing `output_tokens` over the transcript
   worked (946 .. 2744). After call 3 the hook printed the JSON, the transcript
   shows `{"type":"hook_additional_context", "content":["REMINDER-7Q: a third of
   your time is gone"]}` and the model was sent the text `PostToolUse:Bash hook
   additional context: REMINDER-7Q: a third of your time is gone`, and the run's
   final answer quoted it. Not working: the launcher's `START_EPOCH` did not reach
   the hook (`env_START_EPOCH=unset`: `--clearenv`); put it in the command string
   of `settings.json` or `--setenv` it. A run with no tool calls gets none (no
   `PostToolUse`; `UserPromptSubmit` or `Stop` fire without one). Also found:
   under `--max-budget-usd` the harness already sends the model, after each tool
   call, `<total_tokens>...` and `USD budget: $0.00258/$0.25; $0.2474 remaining`:
   a spend reminder exists without a hook. Cost 0.00595 (10 files, 11 turns).

Smallest change: a second mode in `bin/boxed` (say `BOXED_OVERLAY=1`) that binds
`$here` with `--overlay-src`/`--tmp-overlay` instead of `ro` plus the `rw` bind,
sets `GIT_DISCOVERY_ACROSS_FILESYSTEM`, and binds `.venv` support (uv's python)
and the repo `.git` ro; the launcher then passes `--max-budget-usd`, its own
deadline, `--settings` with the hook, and commits W.

Dollars: 0.00560 + 0.00583 + 0.00595 = 0.0174 (the resume under another run id
was refused before any spend).

Left behind: nothing outside `process-trust.kb/028/`. Created and removed: the
`unit`, `unit6` and `w` directories, and the three runs' transcripts under
`trash/boxed-transcripts` (and its measure2 entry, now empty and removed);
`/dev/shm` unused.
