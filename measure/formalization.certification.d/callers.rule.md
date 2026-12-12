# Counting what unseen callers take without needing

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable; not yet
> frozen. Written after the owner's verdicts on PREMISE_TEST's two pairs
> and from the owner's reason for one of them, "unknown code will want to
> address the separable concerns separately, in general", and from
> PREMISE_DECLARED?! (`../simpler.md`). The standing brief for a blind count,
> beside `structure.rule.md`, whose definitions it uses.

## Why

Read `structure.rule.md` first: its *part*, *job* and *glue* hold here,
and you count as it says, except that this file asks for one count only.

Some packages are libraries: code not shown imports them and calls them.
Others are applications: nothing outside refers to them. A reader of a
library must also ask what its unseen callers can call. This count is how
much those callers are made to take that they do not need.

## What you have

Each pair's two sides, and its `premise.md`, which says which of the two
the package is. The premise is the same for both sides.

## The count

In an application, count 0 on both sides.

In a library, a part is *public* where its name has no leading underscore,
and, where the module lists `__all__`, the name is listed; a method is
public where its class and its own name are. A part *does* a job where the
job runs when the part is called, in its own body or in a part it calls.

Code not shown wants each job of the package alone. For each job, find the
public parts that do it, and of them the one that does the fewest other
jobs. Count those other jobs. Sum over the jobs.

- `badge(age, country)`, one public function setting `band` from `age` and
  `vat` from `country` and returning both, is two jobs, and a caller
  wanting either takes the other: 2. Split into public `band(age)` and
  `vat(country)`, with `badge` calling both, a caller wanting either calls
  it alone: 0
- split instead into private `_band` and `_vat`, with only `badge` public:
  2, as for the whole
- `fare(km, child)` that halves a base fare for a child is one job: 0
- the same packages declared applications: 0 each

Where the rule does not settle a place, decide, and list the place under
"judgment calls" with which way you went.

## What to write

You are the sole writer of your output directory, which your prompt names.
Write two files there:

- `counts.tsv`, one line per pair, tab-separated, with a header: `pair`,
  `x_unseen`, `y_unseen`
- `notes.md`: for each pair with a nonzero count, one bullet naming the
  jobs and the parts counted; then a section "judgment calls"; then
  anything about the rule itself that you found unworkable.

Do not say which side you think is simpler, and do not try to guess the
labels.

Report back in under 150 words: that the files are written, how many pairs
had a nonzero count, and how many judgment calls you made.
