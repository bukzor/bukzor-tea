# The policy applied to `python/tea`

> [!DRAFT] agent-authored 2026-12-08 by a sub-agent of the session
> `python-layering`: the sprint's probe ([the
> policy][policy], PROBE, THIRD). `python/` read at `4399688`. Every
> measurement cited is rerun by [`python-tea.d/check.sh`][check]; a line
> marked "predicted" was reasoned and not run.

## Findings

- The tree is close to the policy where the policy has a benefit to offer.
  Three changes were cheap, bought listed benefits, and are made: each
  layer's edges declared in one place with its tests' edges apart, the four
  edge modules dropped, and test support taken off the facades (rows 1 to 4).
- Four differences buy no benefit that [the benefits][benefits] list, and so
  are findings against the policy as it reads: the edge modules as such
  (STRICTIFY's "no module per edge", row 1 alone), `tea/tea.py`'s re-exports
  (OWN_TYPES against SPAN, row 5), the namespace names (row 8), and
  `isinstance` on a class handed in (GRADES, row 10).
- The monitor is the one effect in a strict layer (REQUESTS, AUTHORITY). What
  the policy asks for it costs the owner's own ruling that a monitor is
  placed by name anywhere in a composition (MONITORS); that is for the owner
  (row 7).
- The host is the world side, the core's reference interpreter (REFERENCE).
  The tree already keeps every strict layer from naming it; only its name
  differs (row 8). This answers the first cut's "one layer, two audiences":
  a program is written against the strict side, and a host is the world side.
- Standard-library bindings would bring the only benefits the tree lacks
  entirely (FOREIGN_DECLARED, ONE_OWNER, and AMEND_ONE for a binding), for six modules in strict
  shipped code. They are parked (PARKED), so not now (row 6).

## The layering the policy asks for

In the listing format of [the policy][listing]. A test layer or a
test-support layer is a group of its layer's unit, written `path[tests]` and
`path[testing]` (DECLARED_ONCE, TEST_LAYER, TEST_SUPPORT). The prelude
(`typing`, `dataclasses`, `collections.abc`) is named freely and not listed.
A world-side line may name anything (MAY_NAME), so it lists the
standard-library modules it imports by their own names.

```
bkz/strict/tea: bkz/strict/tea/core bkz/strict/tea/derived bkz/strict/tea/record
bkz/strict/tea/browser:
bkz/strict/tea/core: bkz/bindings/functools bkz/bindings/math
bkz/strict/tea/core[testing]: bkz/strict/tea/core
bkz/strict/tea/core[tests]: bkz/strict/tea/core bkz/strict/tea/core[testing] bkz/bindings/pytest bkz/bindings/re bkz/bindings/random bkz/bindings/itertools
bkz/strict/tea/derived: bkz/strict/tea/core
bkz/strict/tea/derived[tests]: bkz/strict/tea/derived bkz/strict/tea/core bkz/strict/tea/core[testing] bkz/bindings/pytest
bkz/strict/tea/record: bkz/strict/tea/core bkz/bindings/json bkz/bindings/types
bkz/strict/tea/record[testing]: bkz/strict/tea/record bkz/strict/tea/core
bkz/strict/tea/record[tests]: bkz/strict/tea/record bkz/strict/tea/record[testing] bkz/strict/tea/core bkz/strict/tea/core[testing] bkz/bindings/pytest bkz/bindings/sys bkz/bindings/types
bkz/world/tea/core: bkz/strict/tea/core collections itertools
bkz/world/tea/core[testing]: bkz/world/tea/core bkz/world/tea/record bkz/strict/tea/record bkz/strict/tea/core bkz/strict/tea/core[testing]
bkz/world/tea/core[tests]: bkz/world/tea/core bkz/world/tea/core[testing] bkz/world/tea/record bkz/strict/tea/record bkz/strict/tea/core bkz/strict/tea/core[testing] pytest re
bkz/world/tea/record: bkz/strict/tea/record bkz/strict/tea/core
bkz/world/tea/record[testing]: bkz/world/tea/record bkz/strict/tea/core
bkz/world/tea/record[tests]: bkz/world/tea/record bkz/world/tea/record[testing] bkz/strict/tea/record bkz/strict/tea/core bkz/strict/tea/core[testing] pytest
bkz/bindings/functools:
bkz/bindings/itertools:
bkz/bindings/json:
bkz/bindings/math:
bkz/bindings/pytest:
bkz/bindings/random:
bkz/bindings/re:
bkz/bindings/sys:
bkz/bindings/types:
```

- **Strict**: `bkz/strict/tea` is the public interface, `tea/tea.py`, a layer
  above the three it draws from (SPAN). `core` is `tea/core` less its
  fixtures and `testing.py`; `derived` is `tea/derived`; `record` is
  `tea/record`'s `trace.py` and `wire.py`, with the record classes of
  `monitor.py` (`Began`, `Updated`, `Showed`, `Held`). `browser` is
  `tea/browser.py`, the events a browser offers.
- **World**: `bkz/world/tea/core` is `tea/host` (`pump.py`, `hosting.py`),
  which performs what a run asks: the core's reference interpreter
  (REFERENCE). `bkz/world/tea/record` is `Monitor`, which writes records
  to the sink it is handed (row 7). Then the record's tests that now
  monitor a machine (`trace_test.py`) build their records by hand, or move
  to its tests.
- **Bindings**: one per pure standard-library module a strict layer imports
  outside the prelude, each its own unit (PURE_EACH); `pytest` is a foreign
  system like any other (STDLIB, BINDINGS). None is effectful, so none has a
  world side (SINGLETON).
- **Nesting**: `core`, `derived`, `record` and `browser` nest in
  `bkz/strict/tea`, and their world sides in `bkz/world/tea` (NESTING). The
  `host: core` skip of the first cut is gone: no layer names a type it
  reaches only through another.
- **Not in a strict test layer**: the four tests that run basedpyright in a
  subprocess (`par_test.py`, `parent_test.py`, `hosting_test.py`,
  `counter_test.py`; `pathlib`, `shutil`, `subprocess`). They perform an
  effect, so no strict layer holds them (see "What the policy didn't
  answer").
- **Beside `tea/`**: the programs (`ask`, `canvas`, `counter`, `book`) name
  only `tea/tea.py` and `tea/browser.py`, as SPAN asks; measured. `web.py`
  holds a request type (`Get`) beside a module that performs it over
  `urllib`, which the policy would split into a strict layer and its world
  side.

## The tree as it is

`uv run python layering.py`, measured:

```
tea: tea/core tea/derived tea/record
tea/browser:
tea/core:
tea/core[testing]: tea/core
tea/core[tests]: tea/core tea/core[testing]
tea/derived: tea/core
tea/derived[tests]: tea/core tea/core[testing] tea/derived
tea/host: tea/core
tea/host[testing]: tea/core tea/core[testing] tea/host tea/record
tea/host[tests]: tea/core tea/core[testing] tea/host tea/host[testing] tea/record
tea/record: tea/core
tea/record[testing]: tea/core tea/record
tea/record[tests]: tea/core tea/core[testing] tea/record tea/record[testing]
```

That is the tree at `545cbe3`, where rows 1 to 4 below are made (the
Python's unit 072): the layering is one table in `layering.py`, with each
layer's support and tests as groups; the record is an edge of the host's
support and tests and not of the host; no layer keeps a module per edge; no
facade exports test support; and a declared edge that nothing uses is
reported. The rows keep what the tree was at `4399688`, as the measure of
what each change cost.

## Each difference from the tree

Cost is an estimate of what a change touches in `python/`, beside the
README. "Worth it" is this probe's judgement.

| # | The tree | The policy asks | Forced by | Cost | Worth it |
| --- | --- | --- | --- | --- | --- |
| 1 | Four edge modules, `tea/derived/core.py`, `tea/host/core.py`, `tea/host/record.py`, `tea/record/core.py` (78 lines), hand on 70 names of other layers. | No edge modules; each module imports the lower facade itself. | STRICTIFY ("no layer keeps a module per edge"), OWN_TYPES | Delete the four; 17 modules' imports rewritten (about 30 lines); `layering.py`'s `edges` and `against` read row 2's declaration (about 30 lines); `layering_test.py` (about 10). | Yes, with row 2. Alone it buys no listed benefit, but it removes 70 second names and the channel by which fixtures reached shipped code (row 3). |
| 2 | An edge is declared by an edge module existing. | A layer's edges in its dependency list, written once (DECLARED_ONCE); in Python a distribution per layer (DIST). | DECLARED_ONCE, DIST | Now: one table of layers, test groups and edges in `layering.py` (about 15 lines). Distributions: five `pyproject.toml` files and a uv workspace. | The table, yes. Distributions wait on LAYER_COST. |
| 3 | The core's facade exports `fixtures` whole; the edge modules hand on 20 fixture names and the fixtures module; the host's and the record's facades export `testing` whole; `tea/host/testing.py` names the record, so `host: record` is declared for the layer. | Test support is a layer (`[testing]`); an edge only tests use is the test layer's. | TEST_SUPPORT, TEST_EDGE | Three facade lines; `traces.py` and the tests already imported test support by path. Test groups in row 2's table. | Yes. |
| 4 | `layering_test.py` checks that each import is declared, not that each declared edge is used. | A declared edge that the layer's own code never uses is reported. | EDGE_USED | About 15 lines in `layering.py`, one test. | Yes: it is the check that `host: record` passed. |
| 5 | `tea/tea.py` re-exports 14 names of `core`, `derived` and `record`. | A layer gives only its own types; a re-export needs a newtype. | OWN_TYPES against SPAN | A subclass per dataclass gives each name two classes: `key` tells them apart, and `vocabulary(tea, par, ...)` raises on two dataclasses named `Placed`. A sub-protocol per protocol. Or drop `tea/tea.py`, against the owner's PUBLIC_INTERFACE. | No. It buys no listed benefit: a re-export passes a type on exactly as a signature does (PASS_ON), so CONTAINED is the same either way. |
| 6 | Strict shipped code imports six standard-library modules outside the prelude: `functools`, `math` (core); `json`, `types`, `contextvars`, `contextlib` (record). Tests in `tea/` import eight. | A binding per module, each its own unit; no strict layer imports the standard library. | ONLY_LAYERS, BINDINGS, NO_STDLIB, PURE_EACH | Bindings for `functools`, `math`, `json`, `types` (the other two go with row 7). Or none for the core: `value != value` for `isnan` and no `@cache` on `names`, two lines. | Not now (PARKED). |
| 7 | `Monitor.write` finds its sink by the monitor's name in a `ContextVar`, set by `monitoring`; `canvas.py` holds `tea.Monitor("clock", ...)` inside the program. | A strict layer performs no effect, and an authority is handed in as a value. So `Monitor` takes its sink, `Monitor(name, machine, into=sink)`, on the world side; a strict program that wants a monitored part is handed it by its root. | REQUESTS, AUTHORITY, STRICT_ONLY | `monitor.py` (about 30 lines); `tea.py` loses `Monitor`; `canvas.py` takes its clock part from its root; 9 callers (about 50 lines), `trace_test.py` building its records by hand; `spec/README.md`'s monitor section; the TypeScript mirrors it (9 files). Traces under `spec/` unchanged, predicted: they monitor only a run, at the root (`traces.py`). | The owner's call. It gives up MONITORS ("monitored under a name, where machines are composed"): to monitor a part deep in a program, its sink is threaded through every parent. |
| 8 | The host is `tea/host`, a layer beside the record. | The world side, `bkz/world/tea/core`; strict layers under `bkz/strict`. | NAMESPACE, REFERENCE, STRICT_ONLY | A rename: the host's modules and its importers, 6 of them beside `tea/`, all tests but `traces.py`. | Not now: the names are open (NAMES, SPELLING), and no listed benefit rests on NAMESPACE (UNCLAIMED). The tree already keeps the strict side from naming the host. |
| 9 | The pump's queue and its order of performing (the spec's rules 1, 3 and 4) are world-side, in `pump.py`, checked by no trace. | World-side code kept few, since no checker holds it: the pump as a strict machine whose outputs are requests, and a world side that only loops. | FEW, REQUESTS | `pump.py` rewritten (144 lines), `hosting.py` (about 30), much of `pump_test.py` (431). | Not now. It would buy DETERMINISTIC and a trace for those rules; it is a design change the policy prefers, not one it forces. |
| 10 | `Each`, `Sampled` and its `Latest` test an event, held as `object`, with `isinstance` against a class handed in; `Placing` and `Parent` test an `object` for the core's `Placed`. | An unbounded value is only carried; inspecting a higher layer's value by its class is the breach. | GRADES | Below. | The owner's call; it buys no listed benefit. |

The `functools.cache` on `machine.names` is state that outlives a call in the
core, measured; it is unobservable, and goes with `functools` in row 6.

## The `isinstance` difference, priced

Measured: of the 28 `isinstance` and `issubclass` calls in `tea/` outside
tests, four test an event against a class handed in as a value (`machine.py`
224, `sampling.py` 56, 75, 77); four more do so on the world side, where the
policy allows it (`hosting.py` 89, 181, 247, 248). Three test an `object`
for the core's own `Placed` in strict code (`par.py` 58, `parent.py` 62, 65),
and three more on the world side. The rest test what kind of value or class
they were handed: `key`, `refuse_unless_class_of_events`, and the wire's
`encode` and `decode`.

**What GRADES says, and what it doesn't.** Its reason is "inspecting a higher
layer's value by its class is the breach, since that names the class". The
core never names a program's class: the program hands it the class, `Each(Tick)`.
By that reason these sites are no breach. By its grades they are: a value
held as `object` is unbounded, and an unbounded value is only carried.

**What the design gets from a class handed in.** One value is, at once:

1. the test of membership, with the checker's narrowing (`type[M]` to `M`);
2. what a subscription is compared and keyed by, so a run keeps its machine
   (a value, `is_value`);
3. its name on the wire (`{"Tick": null}` in a `Held` record);
4. what `Hold(sources)` asks the host to run;
5. a source with its subclasses (`Tock` under `Each(Tick)`, `Each(object)`
   for everything), and the host's test of a dense source (`issubclass`).

**The policy's alternative, two ways.** Either moves the test from the core
to the world side, which may inspect anything.

A. A typed key, as Elm's subscriptions are built:

```python
@dataclass(frozen=True)
class Source[E]:        # the core's: compared by equality, named on the wire
    name: str

@dataclass(frozen=True)
class Given[E]:         # the core's: what a host gives
    source: Source[E]
    event: E            # carried, never inspected

TICK = Source[Tick]("Tick")   # beside each class a program holds
Each(TICK).step(Given(TICK, Tick(1)))   # gives Tick(1): source == TICK, then a cast
```

The cast is trusted: nothing checks `Source[Tick]("Tock")`. Subclasses are
gone. Cost: the core's `machine.py`, `sampling.py`, `par.py`, `changes.py`
(about 80 lines); the host's `give`, `read` and `refuse_unserved` (about 30);
the 88 `Each` and `Sampled` constructions in 18 files, 10 of them in the four
programs; every trace under `spec/`, as the run's messages become `Given`;
`spec/README.md` and the Lean and TypeScript that follow it.

B. The host gives the class relation as data:
`Given(kinds=type(e).__mro__, event=e)`, built on the world side, and `Each`
tests `self.source in given.kinds`. Programs are unchanged and subclasses
kept. It is the relation `isinstance` computes, for a class with no
`__instancecheck__`, computed one layer up and handed down. Cost: the core
(about 30 lines), the host (about 20), and every trace, as in A.

**What a ruling needs.** Neither alternative gains a benefit of the
benefits page. The one GRADES bears, ROLE_HOLDS, is lost when a layer builds
or inspects a role's representation; a membership test against a class it
was handed does neither, and the core builds no program's value. HERMETIC,
CONTAINED and DETERMINISTIC are the same either way. So either GRADES gains a
benefit that "only carried" buys, or its grades admit a test against a class
handed in as a value, which is a capability (AUTHORITY). B shows the cost of
the letter: the same test, moved up a layer, at the price of every trace.

## The benefits, today and per difference

| Benefit | Today | Gained by |
| --- | --- | --- |
| HERMETIC | For the `tea` layers: every import is declared, there is no cycle, and each layer's tests ran with its dependents unimportable (the first cut's record, before `derived` existed). Not for the standard library: six modules in strict shipped code are no layer. The host's set holds the record for its tests' sake. | 3, 6 |
| TESTED_WITHOUT_DEPENDENTS | Yes, except that the record's tests turn monitors on by name, an ambient effect. | 3, 7 |
| DETERMINISTIC | The core, yes. The record and any program holding a `Monitor` (the canvas) write by an ambient name, though no result changes. | 7; 6 for the trusted base |
| STRONG_BOUNDARIES | The host is handed its performers as values. A monitor reaches its sink by name. | 7 |
| CONTAINED | Trivially: nothing wraps, so every type passes on, through 70 edge names and 14 of `tea/tea.py`. | none |
| FOREIGN_DECLARED, ONE_OWNER, AMEND_ONE for a binding | No: there are no bindings. | 6 |
| WIRING_DECLARED | No: `host: record` is declared for the host and used only by its tests and test support. | 2, 3, 4 |
| ROLE_HOLDS | As far as a constructor asserts its invariant (`Placed`); Python cannot keep a constructor to a facade. | none |

Rows 1, 5, 8 and 10 buy none of these: findings against STRICTIFY's edge
clause, OWN_TYPES for a span, NAMESPACE, and GRADES as written.

## What the policy didn't answer

- **A span's re-exports.** SPAN makes a public interface a layer of its own;
  OWN_TYPES lets it give no type but its own. Under both, `tea.Machine` needs
  a newtype, which breaks the wire. Either SPAN is an exception, or the owner's
  PUBLIC_INTERFACE goes.
- **A class handed in.** GRADES's reason (naming) and its grades (unbounded,
  so only carried) disagree on a class handed in as a value. Nor does it say
  whether reflection every value supports (equality, hashing, a dataclass's
  fields, encoding) is a protocol's operation or inspection by representation;
  `key` and the wire rest on the answer.
- **Effectful tests.** A test layer is strict (TEST_ROOT), but four tests run
  the type checker in a subprocess. And a world-side layer's tests, the
  host's, name the world side, so they cannot be strict.
- **A capability that is a callable.** AUTHORITY hands authority in as a
  value; REQUESTS has a strict layer perform nothing. A performer, or a part
  that writes records, handed into strict code is both. Which wins is unsaid,
  and row 7's cheap form depends on it.
- **A write nobody reads.** A monitor's write changes no result. Whether such
  an observation is an effect under REQUESTS, or a log the policy permits, is
  unsaid; MONITORS needs the second.
- **A cache.** Whether a memo (`functools.cache`) is an effect.
- **Groups in the listing.** How a test or test-support group is written; this
  page writes `path[tests]`.

## For the Python's session

Ordered; each stands alone.

1. Declare the layering once, in a table in `layering.py`: each layer, its
   edges, and its `tests` and `testing` groups with theirs. The host's tests
   and test support declare the record; the host does not. Hold every import
   to the group its module is in, and report a declared edge that no module
   of the group imports (rows 2, 3 and 4).
2. Delete `tea/derived/core.py`, `tea/host/core.py`, `tea/host/record.py` and
   `tea/record/core.py`; each module imports the lower layer's facade itself
   (row 1). `layering_test.py`'s `edgeless` and `facadeless` cases change
   with it.
3. Take test support off the facades: the core's stops exporting `fixtures`,
   the host's and the record's stop exporting `testing`; tests and
   `traces.py` import those modules by path (row 3).
4. Only if the owner rules for it: `Monitor` takes its sink as a value and
   moves to the host's side; `monitoring` and the `ContextVar` go; `tea.py`
   stops exporting `Monitor`; `canvas.py` is handed its monitored clock.
   Rerun `traces.py` to see `spec/` unchanged (row 7).

[policy]: policy.md
[listing]: policy.md#declaring-a-layering
[benefits]: benefits.md
[check]: python-tea.d/check.sh
