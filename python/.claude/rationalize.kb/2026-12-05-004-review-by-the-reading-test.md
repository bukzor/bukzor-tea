---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md # the standard and the minimality rule: your two tests
  - python/.claude/rationalize.md # the acceptance criteria
  - python/README.md # the reading order; read every file it names, whole
  - ~/.claude/must-read.kb/when/asked-to-review-work.md
---

# Review all of `python/` by the reading test

**Parent:** [the plan](../rationalize.md) (fourth)

## Problem Statement

Three units have just reshaped `python/` (`git log --oneline 72323b1.. -- python`).
You come to it cold, which is the point: read it as its first reader would, and
find what does not make sense. You change no code. Your findings become the
next units' briefs.

Apply two tests to every line, the tests and harness included.

1. The reading test. Read each class, field, parameter, type alias, function
   name and docstring into an English statement about the thing. Record it
   where the statement is false, vague, circular, or true only with an
   explanation the code does not give. Two names for one thing, and one name
   for two things, fail it. So does a type wider than what is ever passed.
2. The minimality rule. For each definition, branch, parameter, type parameter
   and module, name the acceptance criterion that needs it. Where none does,
   it is a deletion. Check your claim: `grep` for its users, and say what they
   are.

Known doubts, to confirm, refute or sharpen, not a list to stop at:

- `tea/tea.py` only re-exports.
- Typed aliases exist only to quiet the checker (`get_field`, `load_json`,
  `base_classes`, `type_arguments`).
- `step` narrows to the program's `Message` at one unchecked guard
  (`is_message`); units 002 and 003 record what was tried against it.
- `Reply[C, Outcome]` and `Event[S, Value]` each state a pairing twice.
- `wire.py` after the deletions: what of `equal`, `as_data`, `encode`,
  `encode_kind` is each still for, and are the names true?
- `Response` (the host's answer) beside `Reply` (the program's message), and
  `Arrival`, `Refresh`, `Sent`, `Output`: does each earn its type and its name?
- The docstrings were written across several designs. Find those that describe
  one that is gone.

Write the findings into your Final report, most valuable first, at most 25, one
entry each:

    N. `path:line` -- the line's reading into English.
       Wrong because: ...
       Change: the specific rename, retype or deletion.
       Size: trivial | small | a unit. Confidence the owner would agree: NN%.

Then group them into proposed units with disjoint file lists, or say that they
cannot be made disjoint and give an order. If you find little, say so plainly:
an honest short list is worth more than a padded one.

**Scope (only these files):** this file. Read anything.

## Steps

- [x] Read every file README names, the tests, 002/003's records, the spec's cites
- [x] Grepped each definition's users; checks: 10 failed (the baseline), 8 passed

## Decisions

- Entries are packed to 3 to 4 lines so the 25-entry format fits near the
  60-line cap. No code was changed.

## Open Questions

- Not units, but owner rulings. `is_message` (`tea/loop.py:73`) is confirmed: it
  is a cast by another name. After `fits`, the only thing it still assumes is
  "the program's `Message` lists this kind". 002 and 003 tried everything
  cheaper. Keep it, renamed so that it reads as an assumption, or rule it out.
  `Reply[C, Outcome]`/`Event[S, Value]` (`sources.py:30,46`) is confirmed, and
  forced: pyright rejects a bound that names another type parameter, so
  `Reply[Double, str]` type-checks. No fix is cheaper.
- The checker-only aliases (`get_field`, `load_json`, `base_classes`,
  `type_arguments`) are refuted as defects. Each reads true and costs one line.
- `Response` (host: number and data) beside `Reply` (program: command and
  outcome): each earns its type, since the number is what drops a second
  response. The names are synonyms, and the spec calls the first `Reply`. I
  have no better pair. Owner's ear.
- Proposed: split `step` into `start(program, level)` and `step(program,
  LoopState, ...)`. In both callers the first call is a `Refresh`, so `| None`,
  `from_init` and "init's commands leave ahead" serve no case (`loop.py:57,80-86`).
  This changes the spec, which is why it is a question. 50%.

## Final report

1. `tea/tea.py:1` -- "the public interface of tea". It is false: programs also need `tea.sources.sources`, they use only `Machine` and `Next`, `pump_test` bypasses the file, and 5 of its 12 names have no user through it. Change: delete it; import from the defining modules. Small. 80%.
2. `canvas.py:14` -- "a canvas Command is toggle/resume/step/help". This is one name for two things: `sources.Command` is what a program asks of its host, and this is a keymap verb its parts take. Change: `Action`. Trivial. 85%.
3. `tea/sources/sources.py` -- "`sources.sources.Command`: a source's command". This is a stutter, and false: half the module (Command, Reply, Now) is not sources. A package that exists for two files. Change: `tea/host.py` (`host.Command`, `host.Event`) and `tea/browser.py`; delete the package. Small. 70%.
4. `tea/wire.py:19-92` -- "the library's wire". `encode`, `encode_kind`, `equal`, `as_data`, `is_sequence`, `is_mapping` and `get_field` have one user, `replay.py` (criterion 4). The library uses only `Data` and `is_of`. Change: move those to `replay.py`. Small. 65%.
5. `tea/loop.py:58` -- "the arrival is an Arrival or a Refresh", and `Refresh` says "no arrival". `pump.py:47,61` repeat it. Change: rename the parameter `edge_in` (the trace's key); the `Arrival` docstring should not claim to be all that enters the loop. Trivial. 75%.
6. `tea/sources/sources.py:23-25` -- "a command may instead be held, a level". No code holds one: `Now` is never sent, and nothing ties `Watch(Now())` to `World.now`. `Watch.command: Command[object]` (`:77`) is wider than the one value passed, `Now()`. Change: cut the sentence and narrow to `command: Now`, or rule held commands a criterion. Small. 60%.
7. Docstrings left from gone designs: `pump.py:22` "registered with the runtime" (the pump is the runtime); `loop.py:66` "subscriptions' audience is the runtime"; `machine.py:29` "except those the parent meets itself" (nothing meets one). Change: delete these clauses. Trivial. 70%.
8. `tea/loop.py:51` -- "every loop state has commands sent, an int". It is not the commands; it is the next `CommandNumber`. Change: `next_number: CommandNumber`. Trivial. 65%.
9. `tea/sources/sources.py:53` -- `fits(command, outcome)` reads "the command fits the outcome", which is backwards, and the parameter `output` names a command or subscription. Change: `gives(source, value)`, so that `assert gives(command, outcome)` reads right. Trivial. 65%.
10. `tea/wire.py:38` -- `is_mapping` "a dict is a Mapping[str, object]". The keys are never checked, so it is a cast; it is true only because `json.loads` gives str keys. Change: check the keys, or inline into `as_data`. Trivial. 70%.
11. `replay.py:82` -- `differed: str` with a comment that lists three values. This is a bare str where a checked type stands. Change: `Literal["edge_out", "subscriptions", "view"]`. Trivial. 85%.
12. `loop.py:55`, `pump.py:18`, `replay.py:108` -- `Level` for what `Machine` calls `LevelInput`: two names for one thing (`Message`/`Command` are true specializations; this is not). Change: `LevelInput`. Trivial. 60%.
13. `canvas.py:23,167,209` -- `Binding.help: str`. "help" already names the part, its state, a verb and a view field. The bindings are also given twice (`Canvas(BINDINGS, .., Help(BINDINGS))`). Change: `Binding.description`; drop `Canvas.bindings` and read `self.help.bindings`. Trivial. 60%.
14. Tests: `pump_test.py:66` `events` holds commands and views, not `Event`s; `replay_test.py:133` `shader()` builds the whole view. Change: `seen`, `view()`. Trivial. 80%.
15. `tea/wire.py:56` -- `encode_kind` reads "encode the kind" but encodes the value under its class's name. Change: `encode_tagged`. Trivial. 50%.
16. `canvas.py:41` -- `World` wraps one `Instant`. Change: Canvas's level-input becomes `sources.Instant`; `replay.canvas_level` still parses `{"now": n}`, so the wire is unchanged. Small. 45%.

Units: the findings cannot be made disjoint, because 1, 3 and 4 move imports in every file. In order:
**005, layout** (1, 3, 4): `tea/**`, `*.py`, `README.md`. Mechanical, no wire change.
**006, names and docstrings** (2, 5-16): the same files after 005, all renames
or deletions, wire unchanged. 6 and 16 wait on the Open Questions if the owner
wants them ruled first. Spec owes: its `Reply(tag)` is our `Response`, and
`ask.py:1`, `loop.py:1`, `pump.py:1` cite sections still written in the
`Dispatch` design.
