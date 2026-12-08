# Law 7: a `Sampled` started "just after the same event of both streams" may differ

> [!DRAFT] agent-authored 2026-12-08 by the kernel session (`mealy-kernel`), a
> note. Of `/spec/README.md` at `4d1b327`, "Laws", 7, and the kernel at the
> commit that adds `Tea/FastLayer.lean`'s proofs.

Law 7 holds as the Lean states it, at the heads of the two streams, and is
proved: `Tea.sampled_fastLayer`, `Tea.fastLayer_of_noop`,
`Tea.eachOf_fastLayer_differs` (`docs/dev/mealy-kernel/Tea/FastLayer.lean`).

One clause of its wording is false of `Sampled`: "started at its first state
just after the same event of both streams".

- `D` is the class of `1`, `X` the class of `4`. `xs = [1, 4, 4]`; the host
  gives `ys = [1, 4, 1, 4]`.
- Start `Sampled(D, at=X)` at its first state just after the first `4` of both.
  Of `xs` the rest is `[4]`: it has seen no reading, and gives nothing. Of `ys`
  the rest is `[1, 4]`: it gives `Sample(1, 4)`.
- Run in Lean (`/trash/law7.lean`): `[]` and `[(1, 4)]`.

The fast layer repeats the reading before each event, so a sample started late
is told the latest reading by the host's stream and not by the stream of every
event. What holds, and is proved (`Tea.sampled_readFrom`): the sample started
just after the same event of both gives the same at the host's stream, from its
first state, as at the stream of every event **from the state that holds the
latest reading before that event**. For a machine that does nothing at `D` the
clause holds as written (`Tea.runFrom_readFrom_of_noop`).

Which the spec means is yours: that a subscription taken up mid-stream under a
host that reads `D` is given the latest reading at once (what the host's stream
does, and arguably what a reader of a dense source wants), or that it sees none
until the next. The Python's `Run` starts a newly held `Sampled` at its first
state, so under the fast layer it gives a sample at its first `X` where under
the stream of every event it would give none.
