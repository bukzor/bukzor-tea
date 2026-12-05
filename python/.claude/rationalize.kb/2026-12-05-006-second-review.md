---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md # the standard and the minimality rule: your two tests
  - python/.claude/rationalize.md # the acceptance criteria
  - python/README.md # the reading order; read every file it names, whole
  - ~/.claude/must-read.kb/when/asked-to-review-work.md
  - python/.claude/rationalize.kb/2026-12-05-004-review-by-the-reading-test.md # the first review: its Problem Statement states the two tests and the report's form; its Open Questions and findings 6 and 16 are settled or with the owner
  - python/.claude/rationalize.kb/2026-12-05-005-layout-then-names.md # what was done with those findings, and its Open Questions
---

# Review `python/` again, by the same two tests

**Parent:** [the plan](../rationalize.md) (sixth)

## Problem Statement

The first review's findings have been applied (unit 005). Read `python/` cold
again and apply the same two tests, as unit 004's Problem Statement states
them, with its report form. You change no code. The plan ends when a review
finds nothing worth a unit, so the most useful thing you can report is the
truth about whether this is that review.

Do not raise again what is with the owner: the one assumed narrowing in `step`,
the two type parameters of `Reply` and `Event`, `Response` beside `Reply`, the
checker-only aliases, `Watch` and held commands, `World`, the `start`/`step`
split, and `is_mapping`.

Where the first review looked least, look hardest:

- `replay.py` is now the largest file, about 250 lines for criterion 4. For
  each function, name what a replay needs it for. It took in the old `wire.py`:
  does it read as one thing?
- `tea/pump.py` and `pump_test.py`: for each attribute, parameter and test,
  which criterion needs it?
- The tests: does each test's name state a fact about the thing, and does its
  body test that fact and nothing else?
- `canvas.py`, the longest program: its parts, their states and views.
- Names that 005 chose under time pressure: `gives(origin, value)`,
  `is_message_by_assumption`, `OutputName`, `last_applied`, `parse_edge_in`.

Rank at most 15 findings. For each, also say whether it is worth doing at all:
a rename that trades one adequate name for another is not.

**Scope (only these files):** this file. Read anything.

## Steps

- [x] Read every file README names, both tests, `spec/README.md` (pump, trace, replay), 004 and 005
- [x] Checks at 06da9b1: pyright 0, ruff clean, pytest "10 failed, 8 passed" (the baseline's ten)

## Decisions

- Ranked by worth, not by size. No finding is a unit by itself; together the worthwhile ones (1-7) are one short unit of trivia. 8-12 are listed so the next reader need not re-find them; each says why it is not worth doing.
- `replay.py` reads as one thing: a codec (`equal`, `encode`, `encode_tagged`, `as_data`, `is_sequence`, `is_mapping`) and the procedure, and every function serves a step of the spec's "Replaying a trace": `parse_record`/`parse_edge_in`/the level parsers its step 2 parse, `encode*`/`equal` its step 2 comparison, `Divergence`/`OutputName` its step 3 report, `replay_file` its step 1 "the program its directory names", `main` "every trace". Only `main`'s argv is beyond a criterion (finding 3).
- `pump.py`: every attribute and parameter is criterion 2 (rules 1-4 of "The pump"); `refresh` is rule 1's `None`, `respond_to` rule 3's appender. Nothing to delete.
- 005's names under pressure: `gives`, `is_message_by_assumption`, `last_applied`, `OutputName` read true; renaming any trades adequate for adequate. `parse_edge_in` is good; its siblings are not (finding 2).

## Open Questions

- Spec owes: "The pump" rule 4 says level-outputs are compared "by the equality above" (Data's); `pump.py:78,80` use Python `==` on views, which are program values, not data, until encoded. The Python is right; the spec's sentence should say "by the host's equality of its values", or the owner rules the pump compares encoded views.

## Final report

Verdict: this is nearly the closing review. Nothing found is wrong in design; what remains is wording and two test names. One small unit (1-7, all trivial, wire unchanged) would finish the plan; skipping it loses little.

1. `pump_test.py:30,63` -- "it runs the canvas with a clock and two reconcilers": names the setup, not a fact. The bodies assert (a) each level-output is reconciled only when it changed (5 drains, 3 draws, 3 subscription sets) and (b) a response made during a call queues behind arrivals already queued. Change: `it_reconciles_only_what_changed`, `it_queues_a_response_behind_earlier_arrivals`. Trivial. Worth it. 85%.
2. `replay.py:128,136,188` -- `canvas_level(level)` reads "the canvas's level", `level_of` "the level of": they parse, as `parse_record` and `parse_edge_in` do. One kind of thing, two naming schemes. Change: `parse_canvas_level`, `parse_ask_level`, parameter `parse_level`. Trivial. Worth it. 75%.
3. `replay.py:3,237` -- `[TRACE.jsonl...]`: no criterion replays a chosen file; README's check runs it bare. Change: delete the argv branch and the usage's argument. Trivial. Worth it by the minimality rule; propose it as a criterion instead if the owner debugs single traces. 60%.
4. `canvas.py:56` -- "`frozen`: None while running; else the world's reading it stopped at". False after a "step": `update` moves `frozen` by `step_ms`, so it is the world reading whose time the paused clock shows (`spec/canvas/README.md:34`). Keep the name (the spec's). Change the comment. Trivial. Worth it. 85%.
5. `replay_test.py:15` -- "in the wire this package reads and writes": nothing here writes a trace. Change: "reads". Trivial. 90%.
6. `replay.py:94` -- `as_data`: "checked to be data: no float anywhere". It does not check the int bound of `spec/README.md:22`; its real job is typing JSON as `Data` (`equal` already tells `1.0` from `1`). Change: "`value`, a parsed JSON value, typed as data; a float is refused". Trivial. 70%.
7. `pump_test.py:35-36` -- the pyright note cites `trash/never_output_repro`, which is gitignored: a pointer no other clone can follow. Change: drop the parenthesis; the sentence stands alone. Trivial. 70%.
8. `canvas.py:177-179` -- a one-case `match` binds `action`, used after it. `keymap(self.help.bindings, msg.value)` says the same. Not worth: the match names the message's source, which reads better beside the spec. 40%.
9. `replay.py:160-161` -- `Divergence.differed`, `ours`: a verb and a pronoun as fields, though `__str__` and the spec ("which of the three differed, and both values") read fine. Not worth. 35%.
10. `pump_test.py:24` -- `Sources.give` returns a 0-or-1 list so callers loop. An `if` would be plainer, but it models a source that is not running. Not worth. 30%.
11. `host.py:70` -- `is_of(value, form)`: "form" is vague for a type argument. Not worth: one caller, and the docstring says it. 30%.
12. `pump.py:41-43` -- the trailing comment makes ruff split `None` across three lines. Move the comment above. Trivial, cosmetic. 50%.

Units: one, findings 1-7 (`pump_test.py`, `replay.py`, `replay_test.py`, `canvas.py`), with no wire change. Then the plan is done. Spec owes the pump-equality sentence above, besides 004's list.
