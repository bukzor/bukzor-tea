# The policy against `python/tea`

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`: the
> start of the sprint's probe ([the policy][policy], PROBE). So far it reads
> the Python's own cut against the policy; the policy is not yet applied to
> the tree. `python/` read at `a068d09`.

## The first cut

`python-rationalize`'s unit 068 ([its record][first-cut]), by hand, from the
policy's prose as it stood at `a4cca78`:

```
tea: tea/core tea/record
tea/core:
tea/host: tea/core tea/record
tea/record: tea/core
```

- **core**: the pure machines, what the Lean formalizes.
- **record**: the monitor, wire and trace, by which a binding is checked.
- **host**: the pump and the host, effectful.

Each layer's tests pass with the layers above unimportable.

## The skip edge that is not one

The record's Decision 2 declares `host → core` beside `host → record → core`,
since otherwise "the record's facade would carry the core's names to the
host, a line that reads false."

The host's edge to the record is named by three files: `hosting_test.py`,
`pump_test.py` and `testing.py`. The host's shipped modules, `hosting.py` and
`pump.py`, name the core alone. So in the code that runs, host and record are
peers above core:

```
core:
record: core
host: core
```

Two lines read false, then, and the second caused the first:

- the one avoided: the record giving out the core's names;
- the one written: `host: record`. The host's tests need the record; the host
  does not.

The tests' edge was merged into the host's, as the policy had no way to
declare it apart. The edge files show the same merging: `record/core.py` and
`host/core.py` re-export the core's test fixtures (`Counter`, `Doubled`,
`FirstDoubled`) beside its real names, so shipped code loads test support.

What the policy took from this: READS_TRUE, TEST_LAYER, and SKIP as now ruled.
With the test edge apart, this tree has no skip edge, so it does not test
SKIP; [kids' finance][finance] still has one.

## What the first cut found unanswered

Its five Open Questions, each against the policy as it stands:

| What it found | The policy now |
| --- | --- |
| An edge's submodule and a nested layer of one name collide: `tea/core.py` beside `tea/core/`. | Open. Two of the agent's choices meet: an edge's place is a submodule named for the lower layer (EDGE_SUBMODULE), and a nested layer sits under its parent (NEST_LOWER). |
| A test-only edge is unexpressed. | Answered since: a layer's tests are a layer of their own (TEST_LAYER), so the edge is that layer's. |
| One layer, two audiences (programs; hosts and tests), one facade by rule. | Partly. A public interface that spans layers is a layer of its own (SPAN), which `tea.py` is. The two audiences look like the two namespaces: a program is written against the strict side, and a host is the world side (NAMESPACE). Unprobed. |
| `Each`, `Sampled`, `Placing` and `Performer` tell events apart by `isinstance` on `object`, the policy's breach (GRADES), by the owner's design of subscriptions. | A difference between the policy and the Python's design, recorded and not settled. The probe is to show what changing it would cost. |
| The monitor's `ContextVar` is an effect below the root. | Against REQUESTS, which was a candidate when the cut was made and is ruled since. |

[policy]: policy.md
[first-cut]: ../python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md
[finance]: kids-finance.md
