# Verdicts

Verdict: `A`, `B` or `tie`. Clarity: your words (e.g. plainly, narrowly).

> Agent notes are an agent's reading of the owner's verdicts, from a
> discussion with the owner on 2026-12-12. Their frame is the owner's stance
> from that discussion, which is not yet a ruling:
>
> - Simpler is defined by how code reads as it stands, not by the code the
>   owner would want and not by ease of future change: "Option 2 seems the
>   only rational choice, here."
> - "KISS is the price of the seam" "smells right". Each added function,
>   name or seam costs the reader something, and that cost is weighed against
>   what separating the concerns gains. It can tip a near-tie, but it is not
>   counted a second time as a separate tiebreaker.
> - Ease of change that can be checked now (a part removable alone, a rule
>   stated once) counts toward simpler. Ease of change that depends on
>   guessing future edits does not.
>
> Terms: a reading reason is about how the code reads now. A forecast reason
> depends on guessed future edits or callers. "2×2" means two concerns with
> two cases each. "Previous packet" is
> `measure/test/examples/threshold-judging/PACKET.md`.

## Pair 1

- verdict: B
- clarity: plainly, after some thought
- notes: separable concerns separated, charge has the single concern of sum
- agent notes:
  - A reading reason.
  - Both sides have three functions, so seam cost is equal and drops out. What
    differs is what crosses the seam: A's `with_connection` takes `usage`'s
    output, while B's `connection` reads only `zone`.

## Pair 2

- verdict: I'm unsure, but I'm also unsure whether our theory should be unsure.
- clarity: unclear; needs discussion.
- verdict, after discussion (2026-12-12, to `design-scorer`, before seeing
  this pair's predictions): "yes, there's no clear differnce, in pair 2, i
  think" -- a tie.
- notes: B's `prepare` is two functions masquerading as one. On the other hand,
  there are three usages where both values are needed at the same time... If
  this is the _entire_, stable program, then I feel like there's arguments to be
  had both directions...

    As a reviewer, i'd ask for the tuple to be made into a
    frozen dataclass, mainly bc that lets the typechecker guard against typoed
    names and/or out-of-order tuple unpacking; the code is more resistant to
    errors that come with revision.

- agent notes:
  - "Two functions masquerading as one" is a reading reason. It matches the
    previous packet's Pairs 4, 7 and 11 ("two expression cosplaying a tuple
    function"), where the split won plainly each time.
  - What's new here: all three callers use both halves.
  - The frozen dataclass is a third design that neither side shows. It is
    justified by a forecast reason (safety under revision).
  - The open question: does A's extra seam cost more than `prepare` bundling
    two unrelated values?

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

- agent notes (also apply to Pairs 4 and 5):
  - Read "let KISS win where it's otherwise a toss up" as: the seam costs
    slightly more than separating gains at 2×2. The toss-up was between KISS
    and factoring, so KISS is already counted in the weighing.
  - Conflict with the previous packet: its Pairs 1, 3 and 10 (3×3, 2×2 and
    2×3) have this same shape, independent concerns combined at the end, and
    each chose the split plainly. Its inline 2×2 side was called "oof".
    `simpler.md` records them as `JUDGED_SEPARATED`. Unresolved: either the
    seam's price changed between packets, or one packet's verdicts don't
    reflect the owner's judgment.

## Pair 4

- verdict: A
- clarity: unlear, slight
- notes:

    Very similar conceptually to pair 3. All else equal, KISS should be the
    tiebreaker?

    In a "real" codebase, i'd expect other needs for `packing` beyond `Order` to
    exist, and so would suggest it require `quantity` and not `order`. But here
    I've presumed the exmple is the entire codebase.

- agent notes: see Pair 3. The "real codebase" point is a forecast reason, and
  the owner set it aside.

## Pair 5

- verdict: A
- clarity: narrowly
- notes: Similar to Pair 3.
- agent notes: see Pair 3.

## Pair 6

- verdict: B
- clarity: narrowly
- notes: B is more intelligibile, and so more resistent to misreading and (therefore) errors introduced by changes
- agent notes:
  - "Resistant to misreading" is a reading reason and carries the verdict.
    "Errors introduced by changes" is a forecast reason.
  - One name, one use: B wins if `VAT_RATE` tells the reader enough to repay
    its lookup.

## Pair 7

- verdict: A
- clarity: narrowly
- notes: similar to pair 3
- agent notes (also apply to Pair 8):
  - Pair 8 is this program with the third axle tier and the evening surcharge
    removed, and with the sides swapped. Inline wins in both.
  - This pair is 3×3, and inline still wins. The previous packet's 3×3 (its
    Pair 1) chose the split: "it seemed obvious to me".
  - One way these differ from the previous packet: `adjusted` takes `price`,
    the first concern's output, so data crosses the seam. If that makes the
    seam cost more, it could explain why 7 and 8 differ from the previous
    packet. It does not explain Pairs 3, 4 and 5. The owner hasn't said.

## Pair 8

- verdict: B
- clarity: narrowly
- notes: similar to pair 3
- agent notes: see Pair 7.
