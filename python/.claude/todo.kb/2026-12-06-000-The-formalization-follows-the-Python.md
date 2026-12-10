---
managed-by: Skill(llm-subtask)
status: not-started
---

# The formalization follows the Python

**Priority:** after the Python settles (`../rationalize.md`)
**Complexity:** several units, across the spec, the Lean, the ledger and the traces
**Context:** the owner, 2026-12-06: "let's record a todo to update the
formaliztion side of things with changes we've made, with a skethced list of
things it needs notified about then leave tht for later and get it done in
python. The pyhthon will be referrnces for the formalization process when
making the policy/design updates."

## Problem Statement

Since 2026-12-05 the Python has been reshaped by the owner's reading test, and
several of its changes are changes of design, not of wording. The spec's prose,
the Lean under `docs/dev/mealy-kernel/`, the ledger and the traces still state
the older design. They are other writers' (the coordinator, the kernel
session), and neither has been told. When the Python settles, it is the
reference they update from.

## Current Situation

Where each change is recorded: the plan `../rationalize.md` (its rulings and
"For the owner"), and each unit's handoff file in `../rationalize.kb/`, whose
Final report says what the trace's JSON became.

## What the formalization needs to be told

A sketch, rewritten 2026-12-06 to state the design as it stands after unit
026, not the steps that led there. Each line is what the Python now says and
what it touches. Unit 024 of the plan (one kind of host module) is unruled and
not built.

- [ ] There is one kind of thing a program meets: an event, an instance of
      its own class. A program is given events and causes events. There is no
      command, request, reply, response, route, tag or number, and no message
      constructor carried as data. What a program causes only causes; if it
      has a result, the result is one more event, given to the program only
      if it holds a subscription that matches. Touches: `Tea/Program.lean`
      (`Cmd.reply`, `Route`, `onReply`, `Subs`, `Msg`); the ledger's REQ_RESP,
      ROUTE, DATA_PORTS, SOURCES_NAMED, NESTED_REPLY; the spec's "A program",
      its rule for a reply nobody wanted, and the tag laws and traces written
      for replies. (Units 002, 003, 012, 016.)
- [ ] A program is given an event only if a subscription it holds matches it,
      and is given it once however many match. The loop's state is the
      program's state and nothing more: no record of what is unanswered.
      Touches: `Tea/Loop.lean`, `LoopLaws.lean`. (Units 012, 016, 020.)
- [ ] No level-input. A tea machine is `init`, `update(state, message)`,
      `view(state)`, `subscriptions(state)`. Touches: `Tea/Ports.lean` and
      `Program` (`Level`, `Option Msg`), `Loop`, every law that carries
      `level`; the ledger's DELIVERY, SHAPE, INIT_READS_WORLD,
      LEVEL_INPUT_ENCODING, D4_IS_LEVEL_INPUT, PART_NO_WORLD. Level-outputs
      stay. A source too dense to be given event by event (the time) is
      reached by a subscription, `Sampled`: a reading of it taken at an event
      of another source. Its mealy machine remembers the latest reading and gives it
      at each such event. (Units 010, 011, 022.)
- [ ] Starting is an event. `init` gives only a state and causes nothing;
      a host gives `Started` once, first, as a source like any other, and a
      program that does something at the start holds it. Touches: the Lean's
      `init`, the spec's `start(program)`. (Unit 023.)
- [ ] A subscription is an object of the library's own, not a class and not a
      name: `Each(Ask)`, each event of a class; `Sampled(Time, at=Frame)`,
      which gives `Sample(reading, at)`. (Unit 019.) In the owner's terms (unit
      022): a subscription is a mealy machine over sources (a
      source is a class of events a host can give, a primitive), and a
      program is a tea machine, a mealy machine with a view and
      subscriptions. A mealy machine holds no subscriptions, so there is no
      regress.
- [ ] Edges only (the owner's ruling, unit 031, after a probe of both ends,
      unit 030). A dense source is an edge source of which a host gives only
      some events. The pump steps the mealy machine of each subscription the
      program holds; there is one run, so no reference, no relation between
      two runs and no premise. The owner's definition and fast implementation ("a very formal layer
      and a less-formal but fast layer, with a (ideally, proven) equivalence
      relation between them") are the full stream and the thinned one, and
      what is owed is one lemma about `Sampled`'s machine alone: a run on the
      full stream equals a run on the stream with only the reading just
      before each event it is taken at. The spec's obligation 1 states it.
      The level beside the event (`Tea/Ports.lean`) is a lemma about that
      machine, not the definition.
- [ ] A monitor: a machine wrapped so that it also yields a record of each
      call, `Record(monitor, function, arguments, result)`, and is otherwise
      the machine it wraps. Wants: the erasure law (a monitor changes
      nothing), and a definition of a trace as a run's inputs paired with its
      outputs, valid for a machine when replaying the inputs gives the
      outputs (the ledger's CHECK_BY_REPLAY as a property). The spec's traces
      become the records of a monitor on the program. Touches:
      `Tea/Trace.lean`, `TraceGen.lean`, `TeaTrace.lean`, `Wire.lean`,
      `Data.lean`. (Units 013, 015.)
- [ ] The trace's JSON. A dataclass instance is written under its class's
      bare name; a class held as a value is written as that name; reading
      builds only what the caller's vocabulary holds, and imports nothing by
      name. A subscription: `{"Each": {"source": "Ask"}}`. Every trace under
      `spec/*/traces/` was in the old format and is regenerated (unit 025:
      three traces, written by `python/traces.py`); the Python no
      longer reads them, and its old replay tests are deleted, not failing.
      (Units 013, 015, 019.)
- [ ] The pump reconciles subscriptions before it performs what was caused,
      so that the result of a cause finds its subscription held. The spec's
      rule numbers are kept, their order swapped; whether the spec allows
      either order is the agent's reading, unchecked. (Units 012, 018.)
- [ ] Small: the spec's `level_out` key has no `level_in` beside it now; the
      spec's prose and section names are still in the vocabulary this list
      removes.
- [ ] The TypeScript binding follows the same reference. It is broken now:
      its replay reads the old trace format, and since unit 025 replaced the
      traces under `spec/`, 4 of its tests fail (`pnpm test`, by that unit's
      report; not rerun here); `data.ts` and `replay.ts` cite the deleted
      `trace.schema.json` and `validate-trace.py`.

## From reading the Lean beside the Python

The session `lean-vs-python` read `docs/dev/mealy-kernel/` whole beside
`python/` and `spec/`, at the owner's request. Its lines for this list are in
`../postbox/from/lean-vs-python/000-what-the-lean-needs-told.md`, and are not
copied here: that file is their home. Its claims, unverified by this list's
writer except where said. A formalizer reads it with this list.

- [ ] What it covers: why the relation is a new relation and not a theorem
      about `≈`; that the Lean must now hold a pump, its queue and a host to
      state it; a subscription as a code with decidable equality and a
      function to its machine; a universe for events, with a subclass order;
      first outputs before any event; what gets simpler in `Tea/Loop.lean`
      and `LoopLaws.lean`; that `Tea/Ports.lean`'s level-input is the natural
      statement of the fast implementation.
- [ ] The Lean's own tests are broken now, as the TypeScript's are: `lake
      test` replays every trace under `spec/*/traces/` in the old format and
      requires eight generated files, and unit 025 replaced them all (read
      from `TeaTrace.lean` by that session; not run). The kernel session has
      not been told. The traces change once more in unit 029.
- [ ] A monitor writes no state (the owner's ruling; built, unit 029: the
      records are `Began`, `Updated(message, caused)`, `Showed(view)`,
      `Held(subscriptions)`, and replay threads its own state): a trace
      becomes a run's inputs and outputs in order, which is the kernel's
      `run`. The lines "A monitor" and "The trace's JSON" above predate it.

- [ ] The host (units 024, 031): generic, of one kind of module, a performer
      of a class of cause. The pump causes `Hold(subscriptions)` and
      `Show(view)` when those level-outputs change, beside what the program
      causes. No `Read`, no reader, no clock in the pump or the host. Held
      for later by the owner: a cause whose result is awaited within the
      turn.
- [ ] A formalization of the Python from first principles, by the session
      `python-formalized-for-tea`, with a table of what becomes of each part
      of `Tea/`: `../postbox/from/python-formalized-for-tea/000-the-python-formalized.md`
      (a draft; untracked when this line was written). Its first reduction,
      the level beside the event, was probed and not taken (unit 030); its
      table for `Tea/` predates that.

- [ ] Since unit 033: `match` is gone, and with it the spec's obligation that
      a machine gives only what its `match` matches. "Held" is one rule: a
      message is given only while a subscription that gave it is still held.
      A subscription's machine is stepped at every event the pump takes, and
      at an event of none of its sources gives nothing and keeps its state.
      The thinning statement has one more case (a start just after a reading
      kept in both runs). A trace no longer records `Held` before each
      `Updated`.

- [ ] Since unit 034: the host does the sampling. Before every event that is
      not itself a reading (the world's, a performer's result, `Started`) it
      causes `Read`, and that cause's performer returns a reading of each
      dense source, which is queued just before the event. So the stream the
      pump takes is dense in the thinning statement's sense by the host's
      construction, with one dense source; with several, the others' readings
      stand between (the spec says so, and the statement may want "no event
      not a reading between"). A performer that returns its events
      (`SyncPerformer`) is a performer with a stronger promise, not a second
      kind of module.

- [ ] Since unit 036: the host owns draining (`give` drains; a drain asked
      for while one runs does nothing more), so a result given late is taken.
      Every performer of a class a cause is of performs it. A new pump has
      caused nothing until its first drain causes `Hold` and `Show`. The
      pump's order (bring the world to what a call shows and holds, then
      perform what it caused) has its reason stated and a test. The thinning
      statement now reads "at least the latest reading before each event it
      is taken at", holds for several dense sources, and needs no premise of
      density.

- [ ] Since unit 038, by the owner's ruling: a function stated to be total
      (`update`, `view`, `subscriptions`, a machine's `step`) is total on the
      bounds it supports and asserts outside them, where the bound is one
      Python's types cannot carry. So a function has a domain, the pump's
      step is partial, and a run handed a message outside `update`'s domain,
      or a performer's failure, ends failed and absorbs every later event.
      Any other exception is outside the model. A failed run's trace replays
      without divergence but not to the failure: no record says which call
      raised.

- [ ] Since unit 043, the pump is cut along purity, and the formal part
      stands alone (`python/tea/run.py`, `python/tea/changes.py`). `Run(p)`
      is a mealy machine over events: its state is the program's with the
      machine of each subscription held; at an event it steps each machine,
      gives the program each message once while a subscription that gave it
      is held, and gives the `Output` of each call; then keeps or starts the
      machines. (Corrected 2026-12-07: this list said `Run` is the
      kernel's delayed feedback. The kernel session found it is not, at one
      tick per event, and proved its congruence directly:
      `docs/dev/mealy-kernel/docs/tea-run.md`.) `Changes` is a mealy machine over outputs
      that gives `Hold` and `Show` of what differs from the last. The pump
      queues, fails and performs. The congruence "if a ≈ a' then Run(a) ≈
      Run(a')" is proved by the kernel session, in scratch Lean. The word "level" is gone from the
      Python and the spec. A failed run now stands at a whole event (it
      stood at the last message): if the program raises, nothing of that
      event is performed; if a performer raises, the program has been given
      every message of that event.

- [ ] Since unit 044, composition is an operation: `Par(a, b)`
      (`python/tea/par.py`), a tea machine whose messages, causes,
      subscriptions and view are its parts', placed `First` or `Second`. It
      is the kernel's `par` between two pure functions
      (`docs/dev/mealy-kernel/docs/tea-par.md`), with one difference to
      check: a placed subscription's machine is handed an event in no place
      as itself, not as none (still a pure route). The congruence and what
      it rests on are the spec's "What the formalization is owed", item 5.
      The placing rule is each performer's: a placed cause is performed as
      the cause inside it, and what follows is given in its place. The
      canvas is `Par(clock, help)` with a keymap; its two traces changed on
      12 lines, by placement (8 `Held`, 4 frame messages), and there is a
      fourth trace, `spec/ask/traces/two-side-by-side.jsonl`. On the wire:
      `{"First": {"value": ...}}`, `{"InPlace": {"place": "First",
      "subscription": ...}}`, and a `Par`'s view is a list. The TypeScript's
      and the Lean's trace tests, already broken, have these to follow too.

- [ ] Since unit 046, the laws as the spec states them ("Composition", and
      "What the formalization is owed"): `a ≈ a'` is equal first
      subscriptions and views, and an equal `Output` at each call over any
      messages, by `==`, sequences as sequences; records may differ.
      `Par(a, b) ≈ Par(a', b')` where the parts are equivalent (inherited:
      `docs/dev/mealy-kernel/docs/tea-par.md`); equivalent programs have
      equal runs (proved: `tea-run.md`); the run of a `Par` is its parts'
      runs side by side (tested, `python/tea/par_test.py`). Each part is
      given what follows its own causes and no other part's, and nothing
      else where no parent above it causes events of its own; this rests on
      performing commuting with placing, which a hand-written `Performs`
      must keep and nothing checks. An event of a source is one of its
      class in no place or nested in places. A host takes two performers,
      the program's and the world's; the TypeScript host owes the same.

- [ ] Since unit 048, by the kernel session's reading
      (`docs/dev/mealy-kernel/docs/tea-thinning.md`) and the tenth review.
      An event is a value, of a frozen dataclass: immutable all through and
      hashable; the pump asserts it. A source is never a place class. The
      thinning statement, which replaces every earlier wording on this
      list: keep every event that is not a reading of `D` in no place; of
      the readings of `D` in no place, at least the latest before each event
      of `X`, `X` at any depth. Each part is given what follows its own
      causes and "no part's beside it". Commuting with placing is asked of
      the program's performer, kept by a `Performer` whose modules give
      through the `give` handed with their cause, and unchecked; of the
      world's, only that its readings are in no place, which is asserted.
      `≈` is the kernel's with `==` taken for equality of outputs, and a
      parent must not tell apart what `==` holds equal. A give of several
      events is whole: all are read for and appended, or none.

- [ ] Before the TypeScript and the Lean are ported to composition: weigh
      the kernel session's "place beside the event"
      (`docs/dev/mealy-kernel/docs/tea-places.md`, with a sketch that passes
      every check and leaves the programs and traces as they are). An event
      is never wrapped; whom it is for is an address held beside it. It
      makes "each part is given its own" unconditional, removes the
      assertion that a reading is in no place and "at any depth" from an
      event of a source, and gives an arena a way to address a part. The
      Python's session declined it on 2026-12-07 because it teaches `Run`
      about places (34 lines; scorer 318 to 334). The note's table of what
      composition rests on that nothing checks, and which of those are the
      price of Python, is the list a port should start from.

- [ ] Since units 050 to 053: what an author can write that the checker
      passed and the code could not take is refused, by type where a type
      can say it and by an assertion where the value enters otherwise. An
      event is an `Event` (a hashable dataclass instance) by type, and a
      value all through by the pump's assertion. A class named in `Each`,
      `Sampled` or `Performer` must be a class of events: not a place
      class, a subscripted generic or a protocol. A subscription is a value
      compared by `==`, asserted of each `Output`. `Performer(Read, f)` is
      refused: a reading is asked of a sync performer. `replay` refuses
      records of two monitors in one list. None of this changes a law; it
      narrows what the laws' "any" ranges over.

- [ ] Since unit 055: a cause no module of a `Performer` performs is an
      error that names the cause, as it is caused, whatever the checker
      passes (a `type[...]` admits a class below the one it names). A
      performer's type is taken from its own arguments, not from where it
      is made. A subscription's message that is not a value is refused in
      `Run.step`, naming the subscription. No law changes.

- [ ] Since unit 060 (483190f): `Par` shows each part's view in its place,
      `(First(v1), Second(v2))`, and one rule, `Placed.within(give)`, places
      what follows a placed view and a placed cause alike. The spec's "each
      part is given what follows its own causes" reads "its own outputs".
      A trace's names are read by place. Premises nothing checks: an arena
      gives what follows a placed view through `within`; a parent held by
      hand keeps each part's view in its place or routes what follows it.
      Two traces' views changed, 17 lines (`ask/traces/two-side-by-side`,
      `counter-and-book/traces/clicked-up-up-down`): the TypeScript's and
      the Lean's fixtures follow. `tea/host_refused.py` is now
      `tea/test_host_refused.py`.

- [ ] Since unit 066: places are indexes. `Par` is `MachinePair`, the row of
      two of `MachineParallel(p0, ..., pn)`; `First` and `Second` are gone.
      A value placed is `Placed(place, value)`, `place` an `int` from 0
      (asserted, and not a `bool`); a placed subscription is
      `InPlace(place, subscription)`; a row's state is one per part, and a
      message at an index past it is refused (both asserted). An event the
      world gives past a row's end reaches no part, as any event no
      subscription gives. A vocabulary reads a place's contents by index,
      `Vocabulary(classes, places=(v0, v1))`. The law is flattening, in the
      spec's "Composition": the kernel's `row_succ`, `row_one`, `row_congr`
      (`docs/dev/mealy-kernel/machine-parallel.RowCheck.lean`, scratch). The
      wire: `{"Placed": {"place": 0, "value": V}}`, and
      `{"InPlace": {"place": 0, "subscription": S}}`. Trace lines changed,
      61: `ask/traces/two-side-by-side` 32,
      `counter-and-book/traces/clicked-up-up-down` 17,
      `canvas/traces/run-pause-step` 8,
      `canvas/traces/key-and-frame-together` 4. Owed: the Lean's `Tea/` the row as its pair, by index, and the build's
      law in place of the scratch file; the ledger's `PAIR_AND_PARALLEL` and
      the names; the TypeScript the names, `Placed` and its fixtures.

- [ ] Since unit 067: the spec's traces are of a monitor of the run, not of
      the program. `Running(program)` is `Run` as a tea machine (state a
      `Run`, message an event, cause each call's `Output`), and a host and a
      pump are handed it, or a monitor of it. A trace is `Began`, `Held` and
      `Showed` once, then one `Updated` per event taken, readings included,
      whose `caused` is each call's `Output`. Program-level monitors stay a
      library feature, not in `spec/`; a monitor of a program inside a run
      now records `Held` twice at the start. A name in no place is read in
      the one part's vocabulary that holds it, two being refused. A new
      trace, `held-again/traces/a-tick-then-held-again`, of the fixture
      `HeldAgain`, checks that a subscription taken up again starts its
      machine again. Lines: `ask/traces/asked-twice` 18 to 13,
      `ask/traces/two-side-by-side` 33 to 17, `canvas/traces/run-pause-step`
      24 to 21, `canvas/traces/key-and-frame-together` 18 to 19,
      `counter-and-book/traces/clicked-up-up-down` 18 to 13, the new one 17.
      Owed: the TypeScript implements `Run`, `Running`, `Output`, the wire
      (with reading in no place) and `replay`, and `HeldAgain`, to be checked
      by these traces; no pump or host. The Lean: a trace's statement (the
      account's RECORD and WITNESS) is of `Running`. The ledger:
      `BINDINGS_REPLAY` says what a binding implements (done here, in
      `python/docs/`); the account's WITNESS is met for a run, not for a host
      or pump, and U_MOMENTS is not met: which events were given together is
      in no trace.
- [ ] Since unit 068: `python/tea/` is three packages, one per layer, and a
      binding ports by them. The Lean formalizes `tea/core/` (machine, loop,
      run, changes, par, sampling; `Time` and `Started` are the core's
      events, named by no rule). A binding ports `tea/core/` and
      `tea/record/` (monitor, wire, trace): the traces check those two. It
      ports no `tea/host/` (pump, host) to be checked: no trace checks one.
      Owed: the ledger (`docs/dev/claims.kb/generalized-mvc.md`) and the
      kernel's docs (`docs/dev/mealy-kernel/docs/`) name
      `python/tea/<module>.py`, now `python/tea/<layer>/<module>.py`, and
      `host.py` is `host/hosting.py` (`python/README.md` lists them;
      `spec/README.md` is done). Nothing changed in behaviour or traces.
- [ ] Since unit 065: `Run.step` keeps a subscription's machine only if the
      subscription was held before the event and after each of its calls
      (the account's GATE, taken, and since dropped from it as landed); every other one held starts again. So one
      dropped and taken up again within one event starts again, as across
      two already did: U_REHELD is closed (the account has since dropped the label), and "held" is one notion. Spec
      rule 5 says so. A second trace,
      `held-again/traces/held-again-within-an-event` (17 lines), of the new
      fixture `HeldAgainWithinAnEvent`
      through `HeldAgain`'s script, catches a run that keeps the machine; no
      other trace changed. ERASE now has a test,
      `monitor_test.py::it_gives_what_its_machine_gives_monitored_or_not`.
      Owed: the Lean's `Run` step and the account's RUN item 4 (a machine of
      `K` kept only for `u` held at every turn); the TypeScript's run, and
      `HeldAgainWithinAnEvent`, to be checked by the new trace.
- [ ] Since unit 063: dense sources as a definition and a fast implementation (the account's
      ONE_LAYER, DENSE, HOLD_SOUND, U_UNHELD (since dropped, as settled),
      KINDS_DIFFER; and PUMP's
      "a drain need not end" and U_FAILED, each now a sentence of the
      spec). A source is the stream of all its events; a host may leave out
      any event no subscription held at its turn could tell, and no other.
      A subscription states the sources it samples (`samples`: `Sampled`
      its source, `InPlace` its subscription's, any other none), and the
      host refuses, as each output is performed, one that names a class it
      has read and does not sample it: `Each(Time)`, `Each(object)`. Core
      change: `samples` alone (machine, sampling, par), and `Hold`'s
      docstring. No trace changed. Owed: the Lean, spec item 7 ("a fast
      implementation gives what the definition gives"), from `T:sampled_thins` and
      NOOP, closing `FAST_PROVEN_EQUAL`
      (`python/docs/dev/claims.kb/design/architecture/a-fast-implementation-is-proven-equal.md`,
      whose "the Python owes it a statement" is now met); the account's
      DENSE and ONE_LAYER read as taken; the TypeScript's subscription
      gains `samples` and its host the refusal, with a pump of three
      functions of its host's.
- [ ] Since unit 070: the run's own equality (the account's EQUALITIES,
      U_EQUAL, FAITHFUL_EQ). Core change, exactly: `machine.py` gains
      `key(value)`: two values are equal when their keys are, of one class
      with equal parts (a sequence's items in order, a set's members, a
      dict's items, a dataclass instance's fields), a tuple and a list both
      sequences, a set and a frozenset both sets, anything else by `==`, and
      `nan` equal to itself. `Run.machines` is keyed by `key(s)` and holds
      `(s, machine)`; the run counts messages once by `key`; `Changes`
      compares views by it (sources, classes, as before). So `True`, `1`,
      `1.0` are three, and a float is carried. No trace changed. Owed: the
      account's EQUALITIES taken (`≈` is the run's equality; `same` agrees
      with it on what the wire writes, but two classes of one bare name),
      U_EQUAL told, FAITHFUL_EQ's example now a tuple beside a list; the
      TypeScript's `key` already tells `true` from `1`, and differs at a
      tuple, which it has not, and at `NaN`, which it refuses as a value.
- [ ] Since unit 071 (the constructor form, replacing the class form):
      `Parent(row, holds=h, handed=f, shows=g)`, exported by `tea.Parent`, is
      derived, not core: it lives in a layer above the core, `tea/derived/`,
      written with the core's public interface alone; tentative (one user, the
      canvas). Its state and `init` are the row's; it holds `h(s)`, then the
      row's; `update(s, m)` is the row's `update` folded over `f(m)`, causes
      joined in order, for `m` in no place, and the row's `update` for a
      placed one; its view is `g` of the row's. Every type is inferred from
      the arguments. No law, no trace changed; the spec's "Composition"
      defines it from a row. Unchecked: its own messages are in no place. A
      binding needs it only to write the canvas the same way: the
      TypeScript's canvas, if it is to read the same. The canvas is one
      expression, `CANVAS = tea.Parent(...)`, with no class and no place
      names. Owed: the ledger's PARENT_COMBINATOR (landed, tentative, derived)
      and EVERY_PREMISE_CHECKED (one unchecked rule more); the Lean, nothing.

## Ideas

Not committed; for the formalization to take or leave.

- [ ] View and subscriptions are one thing: each is a function of state that
      shows something to someone, the view to whoever reads the program, the
      subscriptions to its host. So a tea machine is a mealy machine with one
      thing it shows, of which its subscriptions are the part addressed to
      the host. The Lean already has them near this (`Tea/Ports.lean`, one
      output of the machine). The Python keeps two methods, because they read
      better in a program. (The coordinator's idea, 2026-12-06; the owner:
      "add it as an idea to the formalization todo list".)
- [ ] From the prior art (the session `python-formalized-for-tea`,
      2026-12-07;
      `../postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md`):
      what a host is assumed to do, stated formally beside the machine, as
      every rigorous system states its environment; and the options of
      `../todo.md`, "Later", not built, each expressible above the machine.

## Open Questions

Unsettled in the Python, so not yet anything to formalize:

- Whether a host module is one kind, given what was caused and giving events
  (unit 024, unruled).
- The plan's "For the owner" items, each vetoable.

## Success Criteria

- [ ] The coordinator has this list and has turned it into units of its own.
- [x] The traces under `spec/*/traces/` are regenerated, and a replay of each
      against the Python passes. (Unit 025.)
- [ ] `spec/` is checked against the Lean and the ledger by their writers.
- [ ] The wire writes a class as `{"Name": null}` and reads it back as the
      class (plan item 30; `tea/record/wire.py`, `/spec/README.md`, "The
      wire"). Every trace under `/spec/` that holds a subscription changed. The
      account's CLASS_ON_WIRE and WRITABLE are closed by it; U_ABOVE (which
      class is above which is in no vocabulary) is not.
