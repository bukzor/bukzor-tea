# Counting what each reader must read

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable. The
> count READ_FOR_ONE asks for (`../simpler.md`): a reader for each job and
> each fact, each paying one for each thing they must read to get it. No
> price is fitted: a design's cost is the number. Amended from its first
> freeze (7a56298) in three places, each warranted in `../formalization.md`
> (READS_2), tried on the 71 judged pairs, and frozen again at the commit
> that says so: a change after it starts a new test. The standing brief for a blind count, beside
> `structure.rule.md`, whose *part*, *job* and *glue* it uses.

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
alone, and so does each fact it fixes (below). A job either side does has its reader on both sides, the same
reader, so both sides are read for the same jobs: where one side does as
two jobs what the other does as one, both sides have the two readers. The package's jobs are the jobs `structure.rule.md` finds in its
parts, one job wherever it runs. Work on one value, as fixed text added to
it or a clamp testing it, is part of the job on that value, and pieces that
differ only in fixed text or constants are one job.

**Where a reader enters.**

- In a library, at the public part (no leading underscore) that does the
  job with the fewest other jobs. `__all__` does not decide it: it limits
  only `import *`, and the part stays callable by its name.
- In the whole codebase, at a part nothing in the package calls: of those,
  the one that does the job with the fewest other jobs.

A part *does* a job where the job runs when it is called, in its body or in
a part it calls.

**Facts.** A fact is a value the package fixes that decides what a job
gives: a rate, a limit, a threshold, a fixed text. It is one fact however
many places write it, and a fact either side fixes has its reader on both.
Its reader comes to find the value, as one changing it would, and reads
only where it is written: its definition, where a name at module level
holds it (1, as a part); otherwise the part whose body writes it (1), each
piece of that part, and the value itself where the code does not tell what
it is (1). They follow no call. Where it is written in more than one place,
they read each, as below. On a side that does not write it, they read the
part that decides it, the same way.

**What a reader reads,** each counted 1, once per reader:

- each part they open: the one they enter, and each part they follow a
  call into
- in each part they open, each piece: every arm of every test (an `if` and
  its `else` are two, an `if` with no `else` is two, each `case`, each
  entry of a table that selects behaviour), and each job's work outside
  any test, whether or not it is their job's; a part with no piece, only
  glue, counts 1. A reader cannot skip a piece without reading it, whatever
  they pass
- each name of the package's own they read in a part they open: a call or
  reference to something defined elsewhere in the package, 1 whether they
  follow it or not. They follow it, opening what it names, where their job
  runs there, or where the name does not say what it gives, as a letter or
  a word like `process` does not. Python's own names cost nothing
- each fact they must trace, which the code does not tell where it is
  used: a string key, a position in a tuple, a number standing for a case
  or a bare rate, an unannotated parameter whose kind they must infer
- each other place a rule they read is written again, which they must check
  agrees with it
- in each part they open, each local variable the part assigns that the
  pieces they came for neither read nor assign: nothing in one scope tells
  them it does not feed or overwrite what they read, so they must check it. Across a call, the
  parameters tell them, and they check nothing

The side's count is the sum over its readers.

## Examples

The first three examples count job readers only; their facts are read as
the `price` example shows.

`postage(weight, days)`, one function: `if weight > 500` sets a rate (two
arms), `if days <= 1` sets a fee (two arms), and it returns their sum. Two
jobs, rate and fee.

- a library: each reader enters `postage`: 1 part and 4 arms: 5. Total 10
- split into `rate(weight)` and `fee(days)`, each with its two arms, and
  `postage` returning `rate(weight) + fee(days)`, as a library: each reader
  enters their own part: 1 and 2 arms: 3. Total 6
- the same split, as the whole codebase: each reader enters `postage` (1,
  and 1 for holding only glue), reads both names (2), follows their own
  (1, and 2 arms): 7. Total 14; the whole, as the whole codebase, is 10

`prepare(f, text)` returning `(celsius, shouted)` with no test, called by
three formatters that each use both, as the whole codebase: two jobs. The
celsius reader enters a formatter (1, and 1 for holding only glue), reads
`prepare` and follows it (1), opens it (1, and 2 pieces, its two jobs'
work): 6. With `celsius(f)` and `shout(text)` apart and each formatter
calling both, the same reader enters a formatter (2), reads both names
(2), follows `celsius` (1, and 1 piece): 6.

`price(amount)` returning `amount * 1.2`, or `amount * (1 + VAT_RATE)`
with `VAT_RATE = 0.2` beside it, as the whole codebase: the bare `1.2` is
a fact the code does not tell (1); `VAT_RATE` is a name read (1), not
followed, since it says what it gives. The rate is also a fact with its own
reader: bare, they enter `price` (1) and read its piece (1) and the untold
`1.2` (1): 3; named, they enter `VAT_RATE = 0.2` (1): 1.

`invoice(order)` assigning `subtotal`, then `tax` from `subtotal`, then
`shipping`, and returning their sum: the tax reader's piece reads
`subtotal` and assigns `tax`, so they check `shipping` (1), the one local
it neither reads nor assigns. With `tax(subtotal)` a function of its own,
its reader checks nothing there.

## What is not counted

- anything identical on both sides of the pair, since it cancels: you may
  skip a reader whose reading is the same on both sides, and write the
  difference only
- the names of locals and parameters (only the locals above are counted,
  and as checks, not as names), annotations, comments, layout, style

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
