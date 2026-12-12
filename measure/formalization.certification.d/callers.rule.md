# Counting what unseen callers take without needing

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable. Frozen
> for the held-out test of UNSEEN_CALLERS at the commit that says so: a
> change after it starts a new test. Written after the owner's verdicts on PREMISE_TEST's two pairs
> and from the owner's reason for one of them, "unknown code will want to
> address the separable concerns separately, in general", and from
> PREMISE_DECLARED?! (`../simpler.md`). The standing brief for a blind count,
> beside `structure.rule.md`, whose definitions it uses. Tried on the 22
> pairs whose premise is known, by two counters who agreed on every count;
> the package's jobs and what a part does were then defined by examples, as
> both counters had read them. Then all 65 judged pairs were counted by
> two more, the premise read from what the code declares where none is
> stated; where they split, on what is one job, on a flag's factor, and on
> glue between two separate parameters, examples were added.

## Why

Read `structure.rule.md` first: its *part*, *job* and *glue* hold here,
and you count as it says, except that this file asks for one count only.

Some packages are libraries: code not shown imports them and calls them.
Others are applications: nothing outside refers to them. A reader of a
library must also ask what its unseen callers can call. This count is how
much those callers are made to take that they do not need.

## What you have

Each pair's two sides, and, for some pairs, a `premise.md`, which says
which of the two the package is. The premise is the same for both sides.
Where a pair has no `premise.md`, the package is an application only where
its code declares an entry point (`if __name__ == "__main__":`, a
`__main__.py`, or `[project.scripts]` in its `pyproject.toml`), and
otherwise a library.

## The count

In an application, count 0 on both sides.

In a library, a part is *public* where its name has no leading underscore,
and, where the module lists `__all__`, the name is listed; a method is
public where its class and its own name are. The package's *jobs* are the
jobs `structure.rule.md` finds in its parts, one job wherever it runs; work
on one value, as fixed text added to it or a clamp testing it, is part of
the job on that value. Pieces that differ only in fixed text or constants
are one job, wherever they are written. A part *does* a job where the job
runs when the part is called, in its own body or in a part it calls, with
the arguments a caller wanting the job would pass. A caller skips a job
where some argument makes the job change nothing in the result, however
it is written: a flag tested by `if`, or a factor of 1, or a term of 0. A
job run on a value the caller throws away is still done.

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
- `report(t)` returning `f"{celsius(t)} degrees"` is one job, the
  conversion and its text: 0
- `prepare(f, label)` returning `(celsius(f), label.upper())`, the only
  public part, called by code wanting the label as `prepare(0.0, label)`:
  that caller still takes the conversion: 1 for each of the two jobs, 2
- `net(amount, floor=True)` that clamps the net at zero unless `floor` is
  false: a caller wanting the net unclamped passes `floor=False` and takes
  no clamp: 0
- `price(weight, express)` returning `base(weight) * (2 if express else
  1)`, the only public part: a caller wanting the base passes
  `express=False`, and the factor changes nothing; a caller wanting the
  factor takes the base: 1
- `notify_ops`, `notify_dev` and `notify_qa`, each building a subject from
  a summary with its own fixed prefix and a body from a detail with its own
  fixed footer: two jobs, a subject and a body, each done by any of the
  three with the other: 2
- `distance(ax, ay, bx, by)` returning `hypot(bx - ax, by - ay)`, the only
  public part: the hypotenuse is glue on two jobs, a difference of x and
  one of y, and a caller wanting either takes the other: 2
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
