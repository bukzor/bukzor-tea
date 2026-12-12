# Verdicts

Verdict: `A`, `B` or `tie`. Clarity: your words (e.g. plainly, narrowly).

## Pair 1

- verdict: B
- clarity: plainly, after some thought
- notes: separable concerns separated, charge has the single concern of sum

## Pair 2

- verdict: I'm unsure, but I'm also unsure whether our theory should be unsure.
- clarity: unclear; needs discussion.
- notes: B's `prepare` is two functions masquerading as one. On the other hand,
  there are three usages where both values are needed at the same time... If
  this is the _entire_, stable program, then I feel like there's arguments to be
  had both directions...

    As a reviewer, i'd ask for the tuple to be made into a
    frozen dataclass, mainly bc that lets the typechecker guard against typoed
    names and/or out-of-order tuple unpacking; the code is more resistant to
    errors that come with revision.

## Pair 3

- verdict: A
- clarity: unclear and slight
- notes:

    A represents KISS, while B is "well factored". "rule of three" and KISS
    recommend _against_ factoring until indicated, although I personally often
    factor things up front. We should probably let KISS win where it's otherwise
    a toss up?

    I'd personally want to see this as properties on a frozen dataclass i think,
    memoized if/as the computation is significant. In both cases, I think.
    Whether that's motivated by the theory, or even should be, is a matter for
    discussion.

## Pair 4

- verdict: A
- clarity: unlear, slight
- notes:

    Very similar conceptually to pair 3. All else equal, KISS should be the
    tiebreaker?

    In a "real" codebase, i'd expect other needs for `packing` beyond `Order` to
    exist, and so would suggest it require `quantity` and not `order`. But here
    I've presumed the exmple is the entire codebase.

## Pair 5

- verdict: A
- clarity: narrowly
- notes: Similar to Pair 3.

## Pair 6

- verdict: B
- clarity: narrowly
- notes: B is more intelligibile, and so more resistent to misreading and (therefore) errors introduced by changes

## Pair 7

- verdict: A
- clarity: narrowly
- notes: similar to pair 3

## Pair 8

- verdict: B
- clarity: narrowly
- notes: similar to pair 3
