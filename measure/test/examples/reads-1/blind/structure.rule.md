# Counting copies, bundled jobs and choices

> [!DRAFT] agent-authored 2026-12-10 by `simple-f11n`, vetoable; glue added
> to the jobs rule 2026-12-11, after the owner's verdicts on the pairs were
> seen (GLUE, in `../formalization.md`), and its two gaps closed the same
> day, before the held-out pairs of
> `/.claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md`
> were built. Frozen for that test at the commit that says so: a change
> after it starts a new test. The standing brief for a blind count. The
> counter reads this file and the directory `blind/` beside it, and nothing
> else in the repository. `blind/` holds copies of the 55 judged pairs of
> `../test/examples/moves/`, renumbered and their sides renamed x and y, by
> `untold.key.tsv`. The counters' notes are `structure.notes.md` and
> `structure.2.notes.md`, and their counts, rejoined to the pairs' names,
> `structure.tsv` and `structure.2.tsv`.

## Why

We have a small theory of what makes one design of a program simpler than
another. It says a design costs a reader a fixed amount for each of a few
kinds of thing. A tool already counts the easy kinds: parts, branches, names.
Three kinds it cannot see, because they need a reader who understands what
the code is for. We need those three counted for both sides of 55 small pairs
of packages, by someone who does not know which side anyone preferred. That
is you. An honest count matters more than a tidy one: the theory may be
wrong, and a count bent toward it would hide that.

## What you have

`blind/NN/x/` and `blind/NN/y/`, for NN from 01 to 55. The two sides of a
pair are two versions of one small package that does the same job, or nearly.
Which is which, and where they came from, is withheld. Do not read
`blind-key.tsv` or any other file beside `blind/`, and do not look for the
pairs elsewhere in the repository.

## The three counts

A *part* below is a function, a method, or a class taken with its fields.

### Copies

A *rule* is something the program must get the same way everywhere it
matters: a formula, a check, a conversion, a format, a threshold or rate, an
order of steps. A rule is *stated* where the code writes it out, and *used*
where the code calls or names the one place that states it.

For each rule stated in k places where one statement could serve them all,
count k - 1.

- the same check written in three functions is 2
- a constant written out at four sites is 3; named once and the name used at
  four sites is 0
- two functions that happen to look alike but answer to different
  requirements, so that one could change without the other, are 0. Decide by
  asking: if the requirement changed, must every one of these places change
  together?
- a rule written once in the code and once more in a test, an assertion or a
  check that compares against it is 1, like any other

### Bundled jobs

Two pieces of one part are *one job* when they work on common data: both
read or write the same value, or one tests, or works on alone, what the
other computes. Otherwise they are separate jobs that share a part. A
*value* is a parameter, a variable, or a field of the part's own object
(`self`). Any other value's fields are that one value, even where the
pieces read different fields of it: the design that packed them together
says they go together.

A step that only brings together the finished results of separate jobs,
without testing them, is *glue*: any arithmetic on those results alone,
products included; returning them as a tuple or record; formatting them
into one string; passing them on to a call. Glue joins none of them, and is
no job of its own. Fixed text added to one value is work on that value, not
glue.

Decide by moving the glue: if each job were moved into a function of its
own, and the glue stayed behind calling them, the jobs found must be the
same. A count that changes when glue moves between parts is wrong.

For each part, count its jobs beyond the first.

- a function that computes a total and returns it is one job: 0
- `badge(age, country)` that sets `band` from `age`, sets `vat` from
  `country`, and returns `(band, vat)` is two jobs and glue: 1. Split into
  `band(age)` and `vat(country)`, with `badge` calling both, each part is
  0
- `fare(km, child)` that computes `base` from `km` and halves it when
  `child` is one job, since the test on `child` works on `base`: 0.
  Written instead with a `factor` set from `child` and `base * factor`
  returned, it is two jobs and glue: 1. The two are different graphs, for
  in the second nothing the flag decides reads `base`
- `corner(box)` returning `(box.left + box.width, box.top + box.height)`
  is one job, since both pieces read `box`: 0. Given `left, width, top,
  height` as four parameters, it is two jobs and glue: 1
- `cheaper(a, b)` that prices each and returns the one priced lower is one
  job, since the comparison tests both prices: 0
- a function `report(kind, ...)` whose branches on `kind` each do unrelated
  work on different arguments is as many jobs as branches; where every
  branch works on one common argument, it is one job: 0
- a class whose methods fall into two groups, no method of one group touching
  a field the other touches, is two jobs: 1
- a parameter that only selects which job runs is not common data

### Choices

A *choice* is made where a caller must pick among behaviours of what it
calls, by an argument that exists to select one: a flag, a mode string, a
key into a table of handlers, a class or function passed in to be run.

Count each call site that passes such an argument.

- `render(doc, pretty=True)` is 1
- `convert(x, "celsius")` is 1 where the string selects a branch
- an argument that is plain data to be worked on is 0
- a selecting argument left to its default is 0

## What is not counted

- anything identical on both sides of the pair, since it cancels. Count only
  where the sides differ.
- names, annotations, comments, layout, or style
- how many functions, branches or lines there are

Where the rule does not settle a place, decide, and list the place under
"judgment calls" with which way you went.

## What to write

You are the sole writer of your output directory, which your prompt names.
Write two files there:

- `counts.tsv`, one line per pair, tab-separated, with a header: `pair`,
  `x_copies`, `y_copies`, `x_jobs`, `y_jobs`, `x_choices`, `y_choices`
- `notes.md`: for each pair with a nonzero count, one bullet naming what was
  counted, briefly; then a section "judgment calls"; then anything about the
  rule itself that you found unworkable.

Do not say which side you think is simpler, and do not try to guess the
labels.

Report back in under 150 words: that the files are written, how many pairs
had a nonzero difference in each count, and how many judgment calls you made.
