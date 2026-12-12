# What simpler means, after the eight

> [!DRAFT] agent-authored 2026-12-12 by the coordinator. Vetoable.

**Open:** `measure/test/examples/held-out/packet/verdicts.md`, its head and
its Pair 2. **Talk it through with:** `eight-discussant`, which is blind to
the predictions. Settle pair 2 before you open
`measure/test/examples/held-out/VERDICTS.md` or talk to `design-scorer`:
both hold pair 2's predictions.

1. Your stance from the discussion is recorded as "not yet a ruling": simpler
   is how code reads as it stands, not the code you would want and not ease
   of future change. Ease of change that can be checked now counts; ease that
   guesses at future edits does not. Is that your ruling? Your reason on the
   premise test's product, "unknown code will want to address the separable
   concerns separately", guesses at future code, which the stance would
   exclude. UNSEEN_CALLERS (`simple-f11n`'s) reconciles the two by counting
   callers you presume as present uses. A ruling should say whether it does.
2. Of the 55 judged pairs, your account (JUDGED_WITH_CALLERS) covers the
   twelve of the prior packet. Were the 43 move pairs also judged with
   callers presumed? `design-scorer` would tag the 55 by your answer. If you
   cannot say, each tag is chosen blind: the rule first, then a tagger who
   sees the code and not your verdicts.

(Answered 2026-12-12: why the eight part from JUDGED_SEPARATED, filed as
JUDGED_WITH_CALLERS; pair 2, a tie, b6225dc; and every pair of the eight
judged as the whole codebase, "as we'd agreed".)

**If you say nothing:** the stance stays a note, and the 55 are tagged
blind.

**Recorded in:** `measure/simpler.md`, beside GEOMETRIC.
