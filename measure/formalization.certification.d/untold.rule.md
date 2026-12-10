# Counting what code leaves untold

> [!DRAFT] agent-authored 2026-12-10 by `simple-f11n`, vetoable. The standing
> brief for a blind count. The counter reads this file and the directory
> `blind/` beside it, and nothing else in the repository.
> `blind/` held copies of the 43 judged pairs of `../test/examples/moves/`,
> renumbered and their sides renamed x and y, by `untold.key.tsv`. The
> counter's notes are `untold.notes.md`, and its counts, rejoined to the
> pairs' names, `untold.tsv`.

## Why

We are testing one idea about what makes Python code harder to read: that
each place where the code leaves a reader to work something out, which the
code could have named, costs the reader a fixed amount. To test it we need
that count for both sides of 43 small pairs of packages, made by someone who
does not know which side anyone preferred. That is you. An honest count
matters more than a tidy one: the idea may be wrong, and a count bent toward
it would hide that.

## What you have

`blind/NN/x/` and `blind/NN/y/`, for NN from 01 to 43. The two sides of a
pair are two versions of one small package that does the same job. Which is
which, and where they came from, is withheld. Do not read
`blind-key.tsv`, and do not look for the pairs elsewhere in the repository.

## The rule

One untold fact is one place in the code where a reader must work out
something the code does not name:

- a type: a parameter or a return with no annotation
- a meaning
  - a bare number or string standing for a thing that has, or deserves, a
    name (a rate, a status code, a mode)
  - an index into a tuple or list that stands for a field
  - a string key into a dict that stands for a field
  - a dummy argument passed only to fill a slot
  - a position in an unpacked tuple, where nothing names the positions
- a destination: a call or lookup whose target is a name built at run time
- a choice: a case chosen by arithmetic or indexing in place of a branch

Count per place: the same bare number used three times is three.

What is not counted:

- a literal that is plainly itself: `0`, `1`, `""`, `None`, a message
  string, a number in a formula that names itself (`2 * margin`)
- anything identical on both sides of the pair, since it cancels. Count
  only where the sides differ.
- how good or bad a name is. Short or cryptic names are not untold facts.
- density, layout, or style

Where the rule does not settle a place, decide, and list the place under
"judgment calls" with which way you went.

## What to write

You are the sole writer of `blind-count/`. Write two files there:

- `counts.tsv`, one line per pair, tab-separated, with a header:
  `pair`, `x_untold`, `y_untold`, `x_kinds`, `y_kinds`. The kinds are a short
  tally such as `type:4 meaning:3`, or `-` for none.
- `notes.md`: for each pair with a nonzero count, one bullet naming the
  places counted, briefly; then a section "judgment calls"; then anything
  about the rule itself that you found unworkable.

Do not say which side you think is simpler, and do not try to guess the
labels.

Report back in under 150 words: that the files are written, how many pairs
had a nonzero difference, and how many judgment calls you made.
