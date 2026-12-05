---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
