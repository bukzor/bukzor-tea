# Counting what each reader must read

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable; not yet
> frozen. The count READ_FOR_ONE asks for (`../simpler.md`): a reader for
> each job, each paying one for each thing they must read to get it. No
> price is fitted: a design's cost is the number. The standing brief for a
> blind count, beside `structure.rule.md`, whose *part*, *job* and *glue*
> it uses.

## Why

We have a theory that a design costs its readers what they must read to
get what they came for. We need, for each side of some small pairs of
packages, how many things that is, counted by someone who does not know
which side anyone preferred. An honest count matters more than a tidy one:
the theory may be wrong, and a count bent toward it would hide that.

## What you have

`blind/NN/x/` and `blind/NN/y/`: two versions of one small package that do
the same job, or nearly, and `blind/NN/premise.md`, which says whether the
package is a library (code not shown imports it and calls its functions)
or the whole codebase (nothing outside refers to it). Read `structure.rule.md`
for *part*, *job* and *glue*; count nothing it asks for.

## The count

**Readers.** Each job of the package has one reader, who comes for that job
alone. The package's jobs are the jobs `structure.rule.md` finds in its
parts, one job wherever it runs. Work on one value, as fixed text added to
it or a clamp testing it, is part of the job on that value, and pieces that
differ only in fixed text or constants are one job.

**Where a reader enters.**

- In a library, at the public part (no leading underscore, and listed in
  `__all__` where the module has one) that does the job with the fewest
  other jobs.
- In the whole codebase, at a part nothing in the package calls: of those,
  the one that does the job with the fewest other jobs.

A part *does* a job where the job runs when it is called, in its body or in
a part it calls.

**What a reader reads,** each counted 1, once per reader:

- each part they open: the one they enter, and each part they follow a
  call into because their job runs there
- in each part they open, each branch: every arm of every test (an `if`
  and its `else` are two, an `if` with no `else` is two, each `case`, each
  entry of a table that selects behaviour), whether or not it is their
  job's; a part with no test counts 1. A reader cannot skip an arm without
  reading it, whatever they pass
- each name they look up: a call or reference to something defined
  elsewhere in the package that they follow, or must follow to know what it
  gives them. Python's own names cost nothing
- each fact they must trace, which the code does not tell where it is
  used: a string key, a position in a tuple, a number standing for a case,
  an unannotated parameter whose kind they must infer
- each other place a rule they read is written again, which they must check
  agrees with it

The side's count is the sum over its readers.

## Examples

`postage(weight, days)`, one function: `if weight > 500` sets a rate (two
arms), `if days <= 1` sets a fee (two arms), and it returns their sum. Two
jobs, rate and fee.

- a library: each reader enters `postage`: 1 part and 4 arms: 5. Total 10
- split into `rate(weight)` and `fee(days)`, each with its two arms, and
  `postage` returning `rate(weight) + fee(days)`, as a library: each reader
  enters their own part: 1 and 2 arms: 3. Total 6
- the same split, as the whole codebase: each reader enters `postage`
  (1, and 1 for having no test), looks up their name (1), opens their part
  (1, and 2 arms): 6. Total 12; the whole, as the whole codebase, is 10

`prepare(f, text)` returning `(celsius, shouted)`, called by three
formatters that each use both, as the whole codebase: two jobs. The
celsius reader enters a formatter (1, and 1), looks up `prepare` (1), opens
it (1, and 1): 5. With `celsius(f)` and `shout(text)` apart and each
formatter calling both, the same reader enters a formatter (2), looks up
`celsius` (1), opens it (2): 5.

## What is not counted

- anything identical on both sides of the pair, since it cancels: you may
  skip a reader whose reading is the same on both sides, and write the
  difference only
- names of locals and parameters, annotations, comments, layout, style

Where the rule does not settle a place, decide, and list the place under
"judgment calls" with which way you went.

## What to write

You are the sole writer of your output directory, which your prompt names.
Write two files there:

- `counts.tsv`, one line per pair, tab-separated, with a header: `pair`,
  `x_reads`, `y_reads` (whole counts, or counts with the same readers left
  out of both sides)
- `notes.md`: for each pair, its jobs, and for each reader whose reading
  differs between the sides, where they enter and what they read on each;
  then a section "judgment calls"; then anything about the rule itself that
  you found unworkable.

Do not say which side you think is simpler, and do not try to guess the
labels.

Report back in under 150 words: that the files are written, how many
judgment calls you made, and the rule's weakest point.
