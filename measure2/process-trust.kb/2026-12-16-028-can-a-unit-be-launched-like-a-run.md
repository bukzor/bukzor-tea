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
