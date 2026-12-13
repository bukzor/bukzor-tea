# Verdicts

Verdict: `A`, `B` or `tie`. Clarity: your words (e.g. plainly, narrowly).

## Pair 1

- verdict: A
- clarity: clearly?
- notes: Given "enough" other code, some code will care about cups() without any
  concern for heading(). On the other hand, if there's lots of evidence that
  portion is always acceptable, applicable in all applications, portion() _may_
  be preferable. Even then, it just takes one unforseen need to call for
  portion() to be broken up.

## Pair 2

- verdict: tie
- clarity: clearly
- notes: publication, itself, has no effect on the clarity of code.

## Pair 3

- verdict: A
- clarity: plainly
- notes: Both "well factored" and "KISS" argue for case A, where they normally
  disagree. The existence of an unknown range of applications only reinforces
  it -- i'd rule this way if it were an application, too, pretty sure.

    As a reviewer, I'd normally want a class that unifies the math and names the
    consstants, separate from the instantiations of the cases. To what extent that
    depends (or, "should") on the number of callers / surrounding codebase I'm unsure.

## Pair 4

- verdict: B
- clarity: clearly
- notes: the number of variables (in case A), and the amount of scanning i need
  to do to doulbe-check that they're actually disjoint, plus the uncertainty that
  it will remain the case in future argue against A.

## Pair 5

- verdict: depends
- clarity: clear -- except when there's exactly 2 callers
- notes: Given that this is "one program written two ways", it implies that
  schedule() was pushed down to all callers. The verdict then depends on the number of callers.

    - 0: B -- deletion of unused code
    - 1: B -- inlining of a concern that only occurred once, in the universe of
      callers
    - 2: tie -- Ro3 says extraction would be premature. I'm not 100%
      sure I agree unconditionaly though. I think depending on... something, we
      may decide to extract the function even with just two callers.
    - 3+: A -- deduplication, per Ro3

## Pair 6

- verdict: B
- clarity: clearly
- notes: the added semantics makes it much more resilient to misunderstqanding
  and revision mistakes.
