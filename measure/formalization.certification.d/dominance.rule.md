# Classing a pair: dominance or trade-off

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable. The
> standing brief for a blind classification, `clean-room/procedure.md` item
> 11 done on paper, before any agent run checks it. It uses the cost model
> of `clean-room/design.md`, which a classifier receives beside it.

## Why

We measure designs by what they cost to change. For each pair of small
packages, we need to know whether one side costs no more than the other for
every change one could make to what the package must do, or whether each
side wins on some change, so that the answer turns on a weight. Agents will
later carry out changes on both sides and check this; a classification
bent toward any expected answer would make that check worthless.

## What you have

`blind/NN/x/` and `blind/NN/y/`: two versions of one small package that do
the same thing, or nearly. Callers of the package exist and are unknown:
assume some code you cannot see calls every public function (no leading
underscore). Read `design.md` for the cost model: `cost = read + edit +
n · leak`, read starting from empty memory and including search, stopped
only by guarantees (an interface that hides its body, a checker diagnostic,
a failing test). There are no tests here.

## What to do, for each pair

1. **The requirements.** Say in a line what the package must do, as both
   sides do it. Where the sides do not do the same thing, say how they
   differ, and class the pair `different` (step 4).
2. **The changes.** List the single-decision changes to those
   requirements: each value the behaviour depends on (a rate, a threshold,
   a text) changed; each case changed, added or removed; each job's output
   changed in form; and, where a function is public, its result wanted by a
   caller without the rest. Keep to changes of behaviour, not of code.
   Include every change that would cost differently on the two sides; you
   may group changes that cost alike.
3. **Each change on each side.** For each, estimate `read + edit` inside the
   package (lines or definitions a changer must read, search included, and
   edit) and `leak` (whether callers must change, 0 or 1 per caller), on x
   and on y.
4. **The class.**
   - `x dominates` or `y dominates`: on every change, that side's `read +
     edit` and its `leak` are each no greater, and on some change one is
     less.
   - `equal`: no change costs differently, beyond noise you would not
     trust an agent to show (say what you took as noise).
   - `trade-off`: each side wins on some change or some term. Name the
     weight the ranking turns on: `n` (callers), with the crossover `n* =
     Δ(read+edit) / Δleak` where one change trades the two terms; or which
     changes count for more (say which); or the size a change runs to
     against the package's size.
   - `different`: the sides do not meet the same requirements.

## What to write

You are the sole writer of your output directory, which your prompt names.
Write two files there:

- `classes.tsv`, one line per pair, tab-separated, with a header: `pair`,
  `class` (one of `x dominates`, `y dominates`, `equal`, `trade-off`,
  `different`), `weight` (for a trade-off, `n`, `changes` or `width`, and
  `n*` where you found one; else empty)
- `notes.md`: for each pair, the requirements, the changes and their costs
  on each side, and the class; then a section "judgment calls"; then
  anything in this brief or the model that you found unworkable.

Do not say which side you think is better in any other sense, and do not
guess at any label the pairs may have.

Report back in under 150 words: that the files are written, how many pairs
fell in each class, and the brief's weakest point.
