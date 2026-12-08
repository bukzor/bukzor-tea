# May a program carry a fraction?

Asked 2026-12-08. It is your own open question, and `python-rationalize`'s
last choice on the formal account now waits on it.

**Your ruling so far,** in [the spec][spec], "The wire" (2026-12-04,
sensatim): "whole numbers only binds traces and conformance. Whether an
end-user's program may carry a fraction is undetermined."

**Why it is asked now.** A run compares values with Python's `==`, to give a
message once and to show a view only when it has changed. `==` holds `True`
equal to `1`, so two things go silently wrong today ([probe 064][probe], its
first table):

- a view that goes from `Flag(True)` to `Flag(1)` is not shown again;
- a subscription that gives `True` and then `1` at one event has the second
  dropped.

The probe built the mend: one equality, by which two values are the same
when they are written the same on the wire. It rights both. Its price is
that whatever a run compares must be writable, so a float in any message or
view is refused at run time, in every run, traced or not.

**The choice.**

- **Whole numbers in every run.** `python-rationalize` takes the one
  equality. `tea/core` grows by 76 lines, since the encoding moves into it
  from `tea/record`; replaying all the traces takes 6.1 ms where it took 2.3;
  no trace changes. A program keeps time in whole milliseconds and zoom in
  steps, as the canvas does today: its view hands the shader
  `time: Duration`, whole ms (`python/canvas.py`). The host makes floats
  of them where it draws.
- **A program may carry a fraction.** `==` stays, with the two faults above,
  and a program that carries a fraction can be neither traced nor replayed.

A written form for fractions that three languages agree on would be a third
road. Nobody has probed it.

**My position:** whole numbers in every run. TypeScript has no `==` of
values to borrow, and Lean's equality already tells `True` from `1`, so "the
same as written" is what the other two bindings mean in any case: the
TypeScript's core, as built at `d7c8d51`, tells `true` from `1` and takes a
fraction (its README, "Two equalities"). Taking
it in the Python removes a premise from every law of the account (FAITHFUL_EQ:
nothing tells apart what `==` holds equal). The canvas already lives in whole
milliseconds. What it costs you is that pan and zoom, when they join the
canvas, are whole numbers, turned into floats at the shader.

**If you say nothing:** `==` stays in the Python, and the two bindings differ
where a value is `True` at one time and `1` at another: the Python holds them
equal, the TypeScript does not. No trace holds such a pair, so no check
fails.

**Your answer lands in:** the spec's `[!TODO]`, by `python-rationalize`.

**Your answer:**

> [!@bukzor] 2026-12-08: "to me 'fraction' means ratio of
> integers." Then they asked what "carry" denotes, and what the problem is
> if they say yes. Not yet the ruling.

> [!@bukzor] 2026-12-08, on a float: "may carry a float? yes. is it wise? no.
> for reproducibility, comparability, recommend rounding to a precision lower
> than the actual support." On a ratio: "may carry a ratio? obviously yes.
> this was in fact never in question. no there's no "MUST reduce" policy --
> unreduced ratios arrived via the same path are well comparable, should carry
> the same un-reduction".

So this file asked the wrong question: by "fraction" it meant a float. A
ratio of whole numbers, a dataclass of two `int`s, is a value the wire
writes today. A float may be carried, so the one equality as probe 064
built it, which refuses a float in every run, is ruled out; an equality
that admits one, as the TypeScript core's does, is not.

[spec]: ../../../spec/README.md
[probe]: ../../../python/.claude/rationalize.kb/2026-12-08-064-one-equality-and-sources-as-values.md
