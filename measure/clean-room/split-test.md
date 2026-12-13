# split test: factored vs monolith

[!DRAFT] 2026-12-12, the clean-room session. Tests whether the dominance
verdict in `design.md` survives two different ways of splitting R into
decisions.

## R

A command-line program. It reads a CSV of transactions (`date,category,amount`,
one header line), keeps the rows whose date is in `[start, end]`, sums the
amounts by category, and prints the categories by descending total, padded to
20 and 10 characters with 2 decimals.

## Variants

**M: monolith** (8 lines)

```python
def main(path, start, end):
    totals = {}
    for line in open(path).readlines()[1:]:
        date, cat, amt = line.strip().split(",")
        if start <= date <= end:
            totals[cat] = totals.get(cat, 0) + float(amt)
    for cat, total in sorted(totals.items(), key=lambda kv: -kv[1]):
        print(f"{cat:20} {total:10.2f}")
```

**F: factored by stage** (16 lines). The row passes between stages as a
positional tuple.

```python
def parse(path):
    for line in open(path).readlines()[1:]:
        date, cat, amt = line.strip().split(",")
        yield date, cat, float(amt)

def in_range(rows, start, end):
    return (r for r in rows if start <= r[0] <= end)

def total_by_category(rows):
    totals = {}
    for _, cat, amt in rows:
        totals[cat] = totals.get(cat, 0) + amt
    return totals

def report(totals):
    for cat, total in sorted(totals.items(), key=lambda kv: -kv[1]):
        print(f"{cat:20} {total:10.2f}")

def main(path, start, end):
    report(total_by_category(in_range(parse(path), start, end)))
```

**F′: F with the row named** (21 lines). It adds a `Txn` dataclass with
fields `date`, `category` and `amount`. `parse` yields `Txn` objects, and the
consumers read `t.date`, `t.category` and `t.amount`.

## Cost model (rough)

- **read:** the lines a cold reader must read to make the change safely. In
  M that is the whole scope, since anything in one scope can depend on
  anything else. In F and F′ it is `main`, plus each function touched, plus
  any function whose output layout the reader must learn. A positional tuple
  forces reading `parse`; a named field does not.
- **edit:** lines changed.

## Perturbations (single changes to R)

| id | change to R                        | M read/edit | F    | F′   |
| -- | ---------------------------------- | ----------- | ---- | ---- |
| a  | delimiter `,` → `;`                | 8/1         | 6/1  | 6/1  |
| b  | end date becomes exclusive         | 8/1         | 4/1  | 4/1  |
| c  | sort by name instead of total      | 8/1         | 5/1  | 5/1  |
| d  | 0 decimals instead of 2            | 8/1         | 5/1  | 5/1  |
| g  | group by category *and* month      | 8/2         | 14/3 | 10/2 |
| h  | also exclude category "transfer"   | 8/1         | 8/1  | 4/1  |

## Two splits of R into decisions

- **S1, by feature:** input {a}, filter {b, h}, aggregation {g}, ordering
  {c}, output {d}.
- **S2, by data:** row representation {a, g, h}, pipeline parameters
  {b, c, d}.

When a decision's cost is the **mean** of its perturbations, the F′-vs-M
verdict changes with the split:

- S1: F′ loses on aggregation (10 vs 8) and wins elsewhere, so neither
  dominates.
- S2: on row representation, F′ averages 6.7 against M's 8 and wins, so F′
  dominates M.

**The split leaks into the verdict.** The risk flagged in `design.md` is
real. When a decision's cost is instead the *worst* of its perturbations,
neither split shows dominance, so this particular flip depends on using the
mean.

## Findings

1. **The leak comes from aggregating perturbations into decisions.** Compare
   perturbation by perturbation instead, and no split is needed. That gives:
   F′ vs M, neither dominates (g); F vs M, neither dominates (g); **F′
   dominates F** in every row.
2. **Dominance can't depend on the parameterization when it ranges over
   every R′.** Adding perturbations can only remove a dominance, never
   reverse it. So for a guarantee that doesn't depend on any parameterization,
   take "every perturbation" to mean every R′, composites included. A
   dominance found on a sample is provisional, and more perturbations can
   only remove it.
3. **Composite changes favor the monolith in a small program.** M's read cost
   is capped at the size of its scope (8). F's read cost grows with the
   number of pieces a change touches: b+c costs 7 against 8, and a+b+c+d
   costs 11 against 8. At this size, once composites count, no factoring
   dominates M.
4. **Naming dominates above a size you can measure.** F′ beats F on every
   perturbation in the table. Re-checked with search folded into read
   (`design.md`), on one more perturbation:

   **e: `date` becomes a `date` object** (typed signatures, mypy).
   - F: nothing rules out any consumer of the tuple, so the reader reads
     `parse`, `in_range`, `total_by_category` and `main`. Read 13, edit 2.
   - F′: the checker flags only `in_range`. The reader reads `Txn`,
     `read_txns`, `in_range` and `main`. Read 13, edit 3 (the annotation is
     a second record of the decision, like a test).
   - Read+edit: F 15, F′ 16. **F′ loses by one.**

   In general, for a change to a field: F′'s extra cost is reading the type
   plus one edit. Its saving is reading every consumer the checker clears.
   F′ dominates once the cleared consumers outweigh the type. Here that is one
   cleared consumer (5 lines) against the 5-line type plus one edit, a near
   tie. Two consumers or more and F′ wins.

   The threshold is program size, which can be measured statically. It is not
   a weight over unknown changes. So the result is still free of context:
   **naming dominates whenever the named thing has more consumers than it
   costs to read.** That is narrower than "naming always dominates," which
   this section claimed before and has since retracted.
5. **The hard case is a real trade-off, not an artifact.** Factoring by stage
   makes changes inside one stage cheaper. It makes changes that cross stages
   more expensive, because the stage boundaries are new interfaces carrying
   the intermediate representation. A monolith's read cost is flat at its
   scope size. Which one wins depends on how wide the changes are compared
   with the program's size. That is the one weight this example needed.

## For the owner's original question

In a single-purpose program:

- **Whether to factor at all is a bet on how wide changes tend to be.** The
  measure can't decide it without a weight.
- **If you do factor, name what crosses each boundary once it has more than
  one consumer, roughly.** That part needs no weight, since consumer count
  can be measured (finding 4).
- **Factoring by stage (Parnas's flowchart decomposition) is the weak form.**
  Factoring that hides decisions is what has a chance of dominating.
