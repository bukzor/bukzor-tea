# Rationalize the Python

The owner's instruction of 2026-12-05, to session `python-rationalize` (then named
`tea-reply-routing-solution-space`):

> your goal is minimality, rationality for the code at hand. aggressively
> refactor, rename until everything "makes sense" lines of python should "read
> into english" as sensical statements.
>
> repeatedly review code for rationality and minimality, then use subagents to
> improve.

Their examples, and how every unit applies them, are in
[`rationalize.kb/CLAUDE.md`](rationalize.kb/CLAUDE.md). That instruction makes
this session the writer of `python/` while the plan is open.

## Route

Fix, then review, then fix what the review finds, until a review finds nothing
worth a unit.

- [x] [001](rationalize.kb/2026-12-05-001-zero-type-errors.md): the type
      checker passes, so later units have a check to keep.
- [x] [002](rationalize.kb/2026-12-05-002-reply-names-its-command.md):
      `Request.response_as` goes; a reply names the command it answers.
- [x] [003](rationalize.kb/2026-12-05-003-event-names-its-subscription.md):
      the same for subscriptions; no class is a value, on the wire or off it.
- [x] [004](rationalize.kb/2026-12-05-004-review-by-the-reading-test.md): a review of all of `python/` by the reading test and the minimality
      rule, as findings. Later units come from it.
- [x] [005](rationalize.kb/2026-12-05-005-layout-then-names.md): the review's
      findings, as ruled: layout, then names and docstrings.
- [x] [006](rationalize.kb/2026-12-05-006-second-review.md): a second review.
  It found no fault in the design, and small things only.
- [x] [007](rationalize.kb/2026-12-05-007-second-reviews-findings.md): those
      small things.
- [x] [061](rationalize.kb/2026-12-08-061-a-row-of-machines-probed.md): a
      probe, at the coordinator's request on the owner's words of 2026-12-08:
      `MachineParallel`, a row of N parts with places as indexes, and
      `MachinePair` matching it. The brief's writer had read the first sixty
      lines of the kernel session's answer (the row's definition) before
      writing it; the sub-agent is blind to it.
- [x] [062](rationalize.kb/2026-12-08-062-a-run-witnessed-by-its-trace.md): a
      probe: a trace that witnesses a run, so that another binding's run and
      host are checked by replay (the reconciled account's WITNESS).
- [x] [066](rationalize.kb/2026-12-08-066-the-row-landed.md): 061's `row/`
      landed: the rename alone, then places as indexes, the row, and the pair
      as the row of two. (063 to 065 are named in "From the reconciled
      account" and not yet briefed.)
- [x] [067](rationalize.kb/2026-12-08-067-a-run-witnessed-landed.md): 062's
      form landed on the row: the spec's traces are of a monitor of the run.
- [x] [068](rationalize.kb/2026-12-08-068-cut-into-packages.md): `tea/` cut
      into packages, each a layer, with a check that fails on an import
      against the layering. Before the commit the ports start from.
- [x] [065](rationalize.kb/2026-12-08-065-held-is-one-notion.md): "held" is
      one notion (the account's GATE, as it then read), with the tests it and ERASE lacked.
- [x] [064](rationalize.kb/2026-12-08-064-one-equality-and-sources-as-values.md):
      a probe: one equality, and a source as a value of the library's own.
- [x] [063](rationalize.kb/2026-12-08-063-dense-sources-in-two-layers.md):
      dense sources stated as a definition and a fast implementation; a host refuses what it cannot serve.
- [x] [069](rationalize.kb/2026-12-08-069-the-canvas-wiring-probed.md): a
      probe: the canvas's wiring, on the TypeScript port's note, relayed at
      the owner's request.
- [x] [070](rationalize.kb/2026-12-08-070-equal-tells-true-from-one.md): the
      run's equality tells `True` from `1` and admits a float, on the owner's
      ruling that a program may carry one.
- [x] [071](rationalize.kb/2026-12-08-071-a-parent-landed.md): `tea.Parent`
      landed as tentative, on the owner's word, with the canvas written by it.
- [x] [071](rationalize.kb/2026-12-08-071-a-parent-as-a-constructor.md): a
      parent as a constructor above the core, on the owner's two questions
      of 069's price.
- [x] [072](rationalize.kb/2026-12-08-072-the-layering-declared-once.md): the
      layering declared once, tests' edges apart, no edge modules, on the
      layering sprint's probe and the owner's rulings from it.
- [x] [073](rationalize.kb/2026-12-09-073-tea-gives-a-facade-per-reader.md):
      `tea/hosting.py` and `tea/testing.py`, each the facade of a group of
      `tea`'s of its name; code beside `tea/` reaches `tea` only through its
      facades (the owner's GROUP_FACADE, INSIDE, ONE_NAME; names theirs,
      2026-12-09). The same unit's two checks landed at `d41c1d7` and
      `20df77c`.
- [ ] The monitor's strict form (`/layering/monitor.md`, candidate A′):
      `Monitor` a marker, read by whoever makes the run into a strict
      machine whose output is the run's outputs and the records made.
      Deferred: [!@bukzor] 2026-12-12, "agreed, not now; close 030 with that
      trigger". Built in the first unit that changes `python/tea` for
      another reason, so the account, the Lean and the TypeScript follow
      both at once, or when a user of monitoring needs it. Until then a
      monitor writes, inside `monitoring(...)`, to the sink a ContextVar
      names. Filed for the coordinator at `/.claude/todo.md` (`cdd28bd`).

## Acceptance criteria

> [!DRAFT] agent-authored 2026-12-06 (the third review's wording, unit 017),
> vetoable: read off what `python/` holds, not ruled by the owner.

What `python/` must do. Code that none of these needs is deleted
(`rationalize.kb/CLAUDE.md`, Minimality).

1. State `Machine`, the one shape of a program and of its stateful parts, as an
   interface the type checker checks.
2. Run a program: the loop's pure `step`; `Run`, a pure mealy machine over
   events that steps the subscriptions' machines and calls `step`;
   `Changes`; and the pump, which queues, performs `Hold` and `Show` before
   what each call caused, and fails loudly. Starting is an event, `Started`,
   that a program holds or does not.
3. Hold the two example programs, each readable beside `spec/`: `ask.py`, a
   cause whose result is an event it holds, two of them side by side by
   `MachinePair`; and `canvas.py`, a clock and a help by `MachinePair` behind
   a hand-written keymap, a `Parent` of the pair (tentative), the time read
   with `Sampled`.
4. A subscription is an object (`Each`, `Sampled`) that says what its holder
   is given, and a mealy machine; a program is given a message only while a
   subscription that gave it is held. A row of programs side by side is one
   (`MachineParallel`; the row of two, `MachinePair`), each part told apart by
   its index and given its own. A host is a pump and two performers,
   the program's and the world's, and knows no program; the checker refuses
   a host that leaves a cause unperformed where its types can see it, a
   `Performer` refuses it always, as it is caused, naming the cause, and a performer of a class that
   is not a class of events is refused as it is made. The host reads each dense source
   before every event, by the world's sync performers of `Read`, refuses as
   it is held a subscription that names such a source and does not sample
   it, and drains the pump whenever it is given an event.
5. Monitor any machine under a name, where machines are composed; write its
   records as JSON lines and read them back; replay records against a
   machine, naming each call it does not reproduce. A trace names no module,
   and reading one builds only classes in the caller's vocabulary.
   The traces under `spec/` are of a monitor of a program's run
   (`Running(program)`), written by the Python and checked against it, and
   check another run by replay: one that is wrong is named at the event
   where it goes wrong.

## Done when

A review by the reading test finds nothing worth a unit, and the checks in
`README.md` pass.

## State, 2026-12-06

Units 001 to 007 are commits `72323b1..4acbb48`: two reviews, the second
finding no fault in the design. The owner then ruled on what they had left
(below), which reopened the plan. `rationalize.kb/` is kept until the owner has
looked at the whole.

- [x] [008](rationalize.kb/2026-12-06-008-tea-tea-is-the-public-interface.md):
      `tea/tea.py` comes back, as the whole public interface.
- [x] [009](rationalize.kb/2026-12-06-009-probe-canvas-without-levels.md): a
      probe, in `trash/`: the canvas written with edges only.
- [x] [010](rationalize.kb/2026-12-06-010-canvas-edge-only-for-inspection.md):
      the canvas and the library with no level-input, as one commit for the
      owner to inspect. Not ruled.
- [x] [011](rationalize.kb/2026-12-06-011-sampled-an-edge-configuration.md):
      a subscription as an edge configuration: `Sampled`, and its reference
      machine.
- [x] [012](rationalize.kb/2026-12-06-012-a-command-only-causes.md): a command
      only causes; a result is an event of a subscription. The owner's
      proposal, endorsed by the coordinator; built before they said "go".
- [x] [013](rationalize.kb/2026-12-06-013-monitors.md): monitors, and the
      trace as a monitor's records.
- [x] [014](rationalize.kb/2026-12-06-014-probe-an-event-is-its-own-class.md):
      a probe, in `trash/`: an event is an instance of its own class, and a
      subscription is the class.
- [x] [015](rationalize.kb/2026-12-06-015-a-trace-names-no-module.md): a
      trace names no module, and reading one imports nothing (013's reader
      was `pickle` in all but name).
- [x] [016](rationalize.kb/2026-12-06-016-an-event-is-its-own-class.md): an
      event is an instance of its own class; a subscription is the class. The
      owner's ruling, on the probe (014).
- [x] [017](rationalize.kb/2026-12-06-017-third-review.md): a third review,
      of the whole.
  It found the design sound, one fault in `Sampling`, and small things.
- [x] [018](rationalize.kb/2026-12-06-018-third-reviews-findings.md): those.
- [x] [019](rationalize.kb/2026-12-06-019-a-subscription-is-an-object.md): a
      subscription is an object of the library's own, not a class. The owner's
      doubt, shared by the coordinator; built on "I suspect".
- [x] [020](rationalize.kb/2026-12-06-020-two-layers-two-types.md): the two
      layers of subscription get two types, so the checker checks the layering.
- [x] [021](rationalize.kb/2026-12-06-021-a-fast-pump-and-its-reference.md): the
      pump serves `Sampled` itself; `Sampling` stays as the reference; the two
      are tested equal.
- [x] [022](rationalize.kb/2026-12-06-022-every-subscription-is-a-small-machine.md):
      every subscription is a small machine, so the reference is one general
      rule. Then a fourth review, and the handoff to the
      formalization.
- [x] [026](rationalize.kb/2026-12-06-026-like-with-like-and-tests-beside.md):
      unlike code apart (`sampling.py`'s two halves); `tea.py` holds only what
      a program is written with; each test beside what it tests. The owner's
      two instructions, relayed.
- [x] [023](rationalize.kb/2026-12-06-023-starting-is-an-event.md): starting is an event. `init` gives only a state; a
      program that does something at the start subscribes to a `Started`
      event; `tea.UNSTARTED` goes. The owner agrees it differs from the
      `start` they rejected.
- [x] [024](rationalize.kb/2026-12-06-024-the-host-knows-no-program.md): the
      host knows no program. The owner's sub-goal: the natural kinds of host
      module found from first principles, then minimized.
- [x] [025](rationalize.kb/2026-12-06-025-the-spec-retconned.md): `spec/`
      rewritten to state the design the Python now holds, traces regenerated.
      By the owner's word this session writes `spec/` for it.
- [x] [027](rationalize.kb/2026-12-06-027-fourth-review.md): a fourth review,
      cold, of the Python and the spec.
  It found the design sound, the relation's premises wrong by one each way,
  two false statements in the spec, and smaller things.
- [x] [028](rationalize.kb/2026-12-06-028-fourth-reviews-findings.md): those.
- [x] [029](rationalize.kb/2026-12-06-029-a-monitor-writes-no-state.md): a
      monitor writes no state; replay threads its own. The owner's ruling,
      relayed by `lean-vs-python`.
  It found three kinds: a performer, a reconciler, a dense reader. `Read` is
  gone; the host gates nothing; the relation has one premise left. Two folds
  it left for the owner: the pump reads dense sources itself (`trash/024/b`);
  the reference starts a newly held subscription's machine stepped at the
  event it was taken up at, which removes the last premise (`trash/024/c`).
- [ ] The fold round's first candidates, from the session
      `python-formalized-for-tea`'s formalization of the Python
      (`postbox/from/python-formalized-for-tea/000-the-python-formalized.md`,
      its "Reductions"; a draft, the owner's to rule): a subscription's
      meaning stated over (reading, event), so that the pump's `serve` is the
      definition and the reference, the relation and its premise go; whether
      `Each` of a dense source means anything; `accepts` defined as what is
      served.
- [x] [030](rationalize.kb/2026-12-06-030-two-endpoints-probed.md): a probe,
      nothing landed: the level beside the event, and edges only, each built
      in `trash/030/`; the host's kinds recounted with causes that cause
      calls. The owner rules from it.
  It recommends edges only, with one kind of module (`trash/030/E1`).
- [x] [031](rationalize.kb/2026-12-06-031-edges-only-one-kind-of-module.md):
      that, landed. The owner: "Let's go."
- [x] [032](rationalize.kb/2026-12-06-032-fifth-review.md): a fifth review,
      cold, and a search for folds.
  It found the sampling is done by the test driver, not the engine, and
  "held" checked twice with two answers; the rest small.
- [x] [033](rationalize.kb/2026-12-06-033-held-is-one-rule.md): "held" is one
      rule (`match` goes), and the review's smaller findings.
- [x] [034](rationalize.kb/2026-12-06-034-the-host-does-the-sampling.md): the
      host does the sampling, with a reader as a second kind of module (the
      owner: "yes").
- [x] [035](rationalize.kb/2026-12-06-035-sixth-review.md): a sixth review,
      cold, and a search for folds.
  It rated every candidate fold "leave", and found five faults where a host
  meets its arena.
- [x] [036](rationalize.kb/2026-12-07-036-the-host-owns-the-turn-and-its-modules.md):
      those: the host drains; every performer of a cause performs it; rule
      3's reason stated and pinned; the thinning reworded for several dense
      sources.
- [x] [037](rationalize.kb/2026-12-07-037-seventh-review.md): a seventh
      review: is it done?
  "Not done, by one small unit"; the rest is wording.
- [x] [038](rationalize.kb/2026-12-07-038-a-pump-that-failed-says-so.md): a
      pump whose drain raised takes nothing more and says so (the owner's
      "probably highest priority?"), and the review's small ones.
- [x] [039](rationalize.kb/2026-12-07-039-what-the-types-can-carry.md): each
      assertion the types could carry, typed, and the assertion gone (the
      owner: "a poor-typing defect"), the host's missing performer among
      them.
  Performers are now added (`p + q`), and a host whose performer misses a
  cause of its program does not type-check. The coordinator put back the
  run-time error for a cause no module performs: pyright misses a host
  without `Hold` or `Show`, and the cause was silently unperformed.
- [x] [040](rationalize.kb/2026-12-07-040-two-askers-probed.md): the
      two-asker probe, for the owner's ruling on composition. It changes
      nothing, so it runs beside 039.
  It recommends `Par`, composition by position. With the owner.
- [x] [041](rationalize.kb/2026-12-07-041-eighth-review.md): an eighth
      review, of 038 and 039 especially.
  "Done": no finding worth a unit; three small things, fixed by the
  coordinator.
- [x] After 024: the same iterations on the design that results, until a
      review and a search for folds both find nothing worth a unit. Met,
      2026-12-07: the sixth review's folds were all "leave" (035), and the
      eighth review found nothing worth a unit (041).
- [x] [042](rationalize.kb/2026-12-07-042-the-pump-cut-along-purity-probed.md):
      the pump cut along purity, a pure turn and a shell, probed in `trash/`
      for the owner's ruling (`gmvc-layers`' suggestion; the coordinator
      recommends it before `Par` is built).
  Neither form refuted. It recommends B: `Run`, a mealy machine over events,
  and `Changes`, which makes `Hold` and `Show`; the failure rule's state then
  stands at a whole event. With the owner.
- [x] [043](rationalize.kb/2026-12-07-043-the-pump-cut-along-purity.md): the
      pump cut along purity, built: `Run`, `Changes`, and a pump that
      queues, fails and performs.
- [x] [044](rationalize.kb/2026-12-07-044-par.md): `Par`, built; the canvas
      on it.
- [x] [045](rationalize.kb/2026-12-07-045-ninth-review.md): a ninth review,
      of 043 and 044, in two passes: cold first, then with the coordinator's
      suspects and the kernel session's findings
      (`docs/dev/mealy-kernel/docs/tea-run.md`). `Par`'s law holds as
      stated, by both. "Two small units and eight sentences, then done."
- [x] [046](rationalize.kb/2026-12-07-046-what-par-made-false.md): those.
  To make a program that causes `Hold` a type error, a host now takes two
  performers, the program's and the world's.
- [x] [047](rationalize.kb/2026-12-07-047-tenth-review.md): a tenth review,
      cold. "Not done": an unhashable event crashes the run; a give of
      several events is not whole; the program's performer carries an unused
      `ask`. Beside it the kernel session's reading of 046
      (`docs/dev/mealy-kernel/docs/tea-thinning.md`): thinning proved, five
      sentences to mend.
- [x] [048](rationalize.kb/2026-12-07-048-an-event-is-a-value.md): those.
- [x] [049](rationalize.kb/2026-12-07-049-eleventh-review.md): an eleventh
      review, cold, briefed to attack. "Not done", by one small unit: events
      are typed `object`, and a failed pump's host still reads and queues.
- [x] [050](rationalize.kb/2026-12-07-050-an-event-is-hashable-by-type.md):
      those.
- [x] [051](rationalize.kb/2026-12-07-051-twelfth-review.md): a twelfth
      review, cold. "Not done", by one small unit: a place class or a
      subscripted generic named where a class of events is wanted.
- [x] [052](rationalize.kb/2026-12-07-052-a-class-named-is-a-class-of-events.md):
      that. The kernel session's six lines (a machine is stepped only at its
      sources' events) are not landed: as events are wrapped today they need
      the run to look through places, which is why the note's first step was
      declined. The patch is kept, `trash/052/second-step.patch`.
- [x] [053](rationalize.kb/2026-12-07-053-what-the-types-admit-swept.md): one
      agent with one question, what the types admit that the code cannot
      take, swept over the whole surface an author touches (the owner: "it
      may be cost-saving to create an agent with that sole focus"). It
      found seven and mended them, with 23 cases tried and fine.
- [x] [054](rationalize.kb/2026-12-07-054-thirteenth-review.md): a
      thirteenth review, cold: simple as a whole, usable by a newcomer,
      rigorous against the kernel's notes. "Not done", by one unit: a host
      with its performer written inline passes the checker with a cause
      unperformed, silently.
- [x] [055](rationalize.kb/2026-12-07-055-a-cause-nobody-performs-is-an-error.md):
      that. The run refuses an unperformed cause, always; the type refuses
      what it can.
- [x] [056](rationalize.kb/2026-12-07-056-fourteenth-review.md): a
      fourteenth review, cold: a user's work first (a program and a host of
      its own, composed, traced, misused), then the reading.
  "Done": no finding worth a unit; three small things, fixed by the
  coordinator. The plan's "done when" is met a second time, after `Run`,
  `Par` and the sweep.
- [x] Composition is an operation
      (the todo entry "Composition is an operation", done and removed at `a068d09`): `Par` is
      built (044), mended (046 to 055) and used by two cold reviewers on
      programs of their own (054, 056). Left of that task, not this plan's:
      counter-plus-HTTP in `python/` (the coordinator's criterion, vetoable;
      054's probe is `trash/054/counter.py`).
- [x] [057](rationalize.kb/2026-12-07-057-counter-plus-http.md): Elm's
      counter and HTTP example side by side by `Par`, sized against Elm's,
      with a trace that replays: the composition operation's acceptance
      test, given to this plan by the coordinator after the handover. It
      does not touch `tea/`; a gap it shows is reported.
  Built: `counter.py`, `book.py`, `web.py`, the pair a bare `tea.Par`, a
  fifth trace that replays. Three gaps reported to the coordinator, not
  mended (`tea/` is being formalized as it stands): an input a part's view
  names is not placed, so two counters side by side both take one's click
  unless the host places it by the view's position, which nothing states;
  two parts whose classes share a bare name cannot share a vocabulary;
  `init` causes nothing.
- [x] [058](rationalize.kb/2026-12-07-058-a-views-inputs-placed-probed.md):
      the forms that place a view's inputs, and that let parts written
      apart share a wire, probed in `trash/` (the coordinator wants both
      mended before the ports; the ledger's PLACE_BESIDE makes the choice
      this plan's). Nothing lands in `tea/` until the coordinator says the
      two blind accounts are reconciled.
  Probed, four forms, each a passing copy in `trash/058/`. Its
  recommendation: `Par.view` maps each input a view marks (Elm's
  `Html.map`), and names on the wire are qualified only on collision. The
  choice is not made: it waits for the kernel session's blind answer and
  the reconciled account.
- [x] [059](rationalize.kb/2026-12-07-059-views-in-their-places-with-the-walk-kept-once.md):
      the two blind accounts disagree (058: map marked inputs; the kernel,
      `docs/dev/mealy-kernel/docs/tea-view-inputs.md`: show each view in
      its place). The form the kernel names and neither built, the arena's
      walk kept once in `tea/` and the vocabulary read by place, built in
      `trash/` and set against 058's on one set of hard cases.
  Built (`trash/059/P/`), and right or refused by the checker on every
  hard case where 058's form is right, and on two where it is silently
  wrong (the canvas's on-screen key; an unmarked input). It is silently
  wrong where an arena unwraps a place by `.value` and not by `within`.
- [x] [060](rationalize.kb/2026-12-08-060-views-in-their-places.md), to
      land, on the coordinator's word of 2026-12-08 (both accounts are in): views in their places (vetoable item 20), from
      `trash/059/P/`; with it, whether an arena can be kept from `.value`,
      qualifying on collision for a parent that unwraps two `View`s, and
      `host_refused.py` renamed as test support.
- [x] The handoff of the formalization list to the coordinator: pointed
      at it 2026-12-07, current through unit 056.

## The owner's rulings, 2026-12-06

Sensatim, except where quoted.

The principles these rulings add up to, what motivates each and what each
decided, are a ledger: [`../docs/dev/claims.kb/design.md`](../docs/dev/claims.kb/design.md)
([!DRAFT] agent-authored 2026-12-08, vetoable).

- `tea/tea.py` is the public interface, and the pattern is the owner's own
  (`rationalize.kb/CLAUDE.md`, "The program is the reader"). Unit 005 deleted
  it against their ruling of 2026-12-04; 008 restores it.
- No `start` beside `step`: "It seems to me it can't be minimal."
- "I like the unification on Command" was a preference among the options known
  then, not a requirement.
- A goal: "make the host entirely generic. Eventually, before we're '1.0', the
  host should need no program-specific code, or at most modular, reusable code.
  With the number of 'kinds' of module minimized (ideally, zero)."
- `Response` beside `Reply` is "not a ruling. open for rationalization, entire
  replacement."
- Time on every event is rejected "as a special casing workaround"; wanted is
  "a generic solution for this and other, similar prroblems": "a declarative
  edge configuration", construed as a subscription. Its meaning is a machine;
  "the engine implements such things 'in hardware' -- think oscilliscope
  settings pre-processing raw voltage."
- Monitors: "explicit Monitors inserted just where we want", "to avoid ad-hoc
  special casas about where/how to tqake traces but isntead allow it to be
  explicitly denoted/configured", and as "a generic tool for driving,
  producing data for visualizations/debugging."
- Order: the Python first; the formalization later, from it.
- Subscriptions are classes: "we could have subscriptions be classes
  invariantly, and check subscriptions with isinstance invariantly", and
  "using classes for subscriptions, encoded to an idnetifier-string matches
  those future improvements well enough." The future improvements, held
  "indefinitely": predicates as classes that implement `__instancecheck__`
  (`AttrGreater(y=2)`), and an encoding of classes to JSON for them.
- Then, having seen it built: "is class-based subscriptions helping us more
  than it's causing pain? I suspect we might should use our own objects rather
  than types."
- A definition and a fast implementation: "a very formal layer and a less-formal but fast layer, with a
  (ideally, proven) equivalence relation between them". The edge-only layer as
  an internal detail: "i like the sound of this". Every subscription a small
  machine: "the right thing for the formalism. But we still want to enable
  separation of formal-definition from implementation." The pump serving
  `Sampled` directly: "To the extent that it matches the formalized (or,
  formalizable) definition, yes. But only to that extent."
- To "'every subscription is a small machine' makes `Each` and `Sampled` one
  kind in the formal layer": "yes, plan it."
- "i don't know if 'smaller' is the right goal. often making things simpler
  means more, simpler pieces, which needs more lines".
- Terms: a "mealy machine" (a state and a step; what a subscription is) versus
  a "tea machine" (that, with a view and subscriptions; what a program is):
  "i'd term those 'mealy machine' versus 'tea machine'".
- On starting as an event (`init` gives only a state; a program subscribes to
  a `Started` event; no `tea.UNSTARTED`), asked whether it differs from the
  `start` rejected above: "I do agree, yes."
- "let's update, retcon the spec. it will be useful for formalization
  handoff? and the old spec is in version control history."
- Relayed by the session `bukzor-tea-git-63`, as verbatim: "My aim is to get
  things to minimal." "let's separate groups of code with differernt
  properties: the two halves of sampling.py are unlike each other." "remove
  items from te4a.py that are only "exerntally" used by tests -- any such
  tests should "move in" as sibling files, x.py tested by x_test.py"
- On the host's modules, of a brief that named "the one kind": "this phrase
  makes me nervous. I'd rather that you/they determine the natural number of
  module-kinds from first principles, then work to minimize them. The *ideal*
  number is zero, although i can't imagine how that could happen."
- Of the host unit: "then we'll do the same folding/unificagtion/
  simplification iterations on the resulting design".
- Relayed by the session `lean-vs-python`: "just define trace equality, for
  that particular purpose, as not including internal state and/or modify that
  particular monitor to not write out state in fact, perhaps monitors should
  never write out state." And to "monitors never write state", with its
  consequences: "agreed."
- On unit 024's result and the reductions proposed after it. Of "`Read` was a
  call disguised as a cause": "This smells of overfit. What's wrong with 'a
  call disguised as a cause'? The intent is to cause a call." Of the host's
  clock: "smells of treating time specially again. 'clock' should be treated
  as just one of innumerable edge-sources." Of whether an `Each` of a dense
  source means anything: "Yes. Why wouldn't it? ... It does have a meaning,
  just it may be infeasible to use." Of "six things go": "that sounds
  attractive." Of deleting a day's work: "decision making should be done
  looking at incremental cost over incremental gain. Deleting code isn't
  much of a cost. And deleting code is a savings in terms of maintenance
  costs."
- Of the probe's finding that `Read`'s fault was an answer needed within the
  turn: "I do want to *eventually* support a fast-path for events that can be
  caused then "awaited inline", as it were. But it seems to be causing
  problems to try to put it in now, so let's just save it as a future
  improvement." And of unit 031, edges only with one kind of module: "Sounds
  good. Let's go."
- Of the fifth review's fix for sampling. A reader as a second kind of
  module: "yes." Reading before every event: "Sure. I wonder how much work it
  would take to get these to be lazily evaluated, called upon need. But if
  it's going to cause complication and churn, save it for later."
- Then: "tell me: how come a reader isn't a 'performer of a read' ?" The
  coordinator withdrew its recommendation of a second kind: a reader is a
  performer that gives before it returns (unit 034, amended; vetoable).
  And: "So it's more like Performer versus SyncPerformer?"
- 2026-12-07, of a pump that fails: "in python, we model 'total functions'
  as functions that raise AssertionError when out of supported bounds.
  ideally our types mean that we don't need such assertions, but if the pump
  handles assertionerror appropriately, it can treat the rest as 'total'.
  only non-assertionerror exceptions should count against totality. Pretty
  sure..."
  The coordinator read it as: the pump fails loudly and takes nothing more
  at any exception (not: drops the message and carries on); the spec states
  an `AssertionError` as an outcome the model has, and promises nothing
  after any other. The owner: "the first reading is right; you nailed it".
  And: "to the contrary, an assertionerror that could/should be a
  typechecking error 'should' be counted as a poor-typing defect. as
  mentioned, ideally we have no need for asssertions, but given we don't
  have dependent types i don't know that's feasible."
- 2026-12-07, when the coordinator of this plan listed four choices about
  composition as rulings it was waiting for: "None of these are things i
  care about directly. What I care about: formalism is rigorous and simple,
  implementation is useful and usable." And of this list of vetoable items:
  "vetos are not, by default, items 'waiting for you'." So design choices
  inside `python/` and `spec/` are made here, judged by those two
  sentences, and reported.
- 2026-12-07, of reporting pyright's inference gap upstream: "yes. make a
  separate tmux-window+claude-session for that."
  (`todo.kb/2026-12-07-001-Report-the-pyright-inference-gap-upstream.md`.)
- 2026-12-07, when the coordinator said that after one more review it would
  have one unit sweep every parameter for what it admits that the code
  cannot take: "it may be cost-saving to create an agent with that sole
  focus".
- 2026-12-08, as unit 067 ran: "tentative suggestion: use new, separate
  packages where you want a strong assertion of separate-ness". And: "the
  `python-layering` session is working on related concepts, at an abstract
  level; ask boss whether it would pay off to discuss with them". The
  coordinator's answer: no, since that sprint ends in its own cut of
  `python/tea`, and the two are a blind pair only if neither sees the
  other's first. Unit 068 cuts from `/layering/policy.md` as it reads.

## Vetoable, not waiting

Agent decisions, each of which stands unless the owner vetoes it. Nothing
here waits for the owner (the owner, 2026-12-07: "vetos are not, by default,
items 'waiting for you'").

1. Ruled by the owner, 2026-12-07, to the coordinator (the ledger's
   `LEVEL_DROPPED`, `docs/dev/claims.kb/generalized-mvc.md`): "yes, it seems
   like we're dropping 'level' as a concept. we've generalized the same idea
   in our Sampled subscriptions, which the core tea system need not know
   about". The machine, loop, pump and host name no `Sampled`. Still the
   agents' and vetoable: the host reads each dense source before every
   event (034), which is the one thing in the core that exists for sampling.
2. The pump brings the world to what a call shows and holds before it
   performs what the call caused (012; its reason stated and pinned in 036).
3. A subscription is an object of the library's own (019), built on the
   owner's "I suspect", reversing "classes invariantly" of the same day.
4. The old trace format, `replay.py` and its ten tests are deleted (013); the
   traces under `spec/` are written by the Python (025), and broke the
   TypeScript's and the Lean's tests, which their writers know.
5. `tea.py` holds only what a program is written with (026): the coordinator's
   literal reading of the owner's relayed instruction.
6. "Held" is one rule (033): `match` is gone, and a trace no longer records
   `Held` before each `Updated`.
7. Every performer of a class a cause is of performs it (036), replacing "the
   first class in its method resolution order" (033). [!DRAFT] 2026-12-07.
8. A pump whose drain raised does nothing but fail: it does not stop the
   sources, clear the queue, or give the program the failure (038). [!DRAFT]
   2026-12-07. (That it fails loudly and takes nothing more is the owner's
   ruling, above.)
9. Performers are joined by `p + q`, a performer of what either performs,
   in place of a tuple of modules (039): what it took for the checker to see
   a missing performer. [!DRAFT] 2026-12-07.
10. The pump is cut along purity, in the probe's form B, before `Par` is
    built (043): `gmvc-layers`' suggestion and the coordinator's
    recommendation, taken on this session's judgment. With it, a failed run
    stands at a whole event, where it stood at the last message.
11. Composition is `Par`, by position, binary; a composite's traces show
    placement; composing by hand stays allowed, with no law claimed where a
    parent inspects a part's state (044, to brief). The host gives what
    follows a placed cause in its place, which the coordinator reads as
    within the owner's "a cause only causes" (012): it pairs a result with a
    place, not with its cause.
12. A placed cause is performed by each performer of the cause inside it,
    which gives what follows in the same place: the rule is the performer's,
    not the host's (044). A host is handed anything that performs
    (`Performs`, a protocol), and with that the checker refuses a host
    without `Show` or `Hold`, so the run-time assertion of 039 is gone.
13. A new trace, `spec/ask/traces/two-side-by-side.jsonl`, and the canvas's
    two traces changed on 12 lines, by placement (044).
14. A host takes two performers, the program's and the world's
    (`Host(program, performer, world)`), each handed only its own causes, so
    that a program that causes `Hold` or `Show` does not type-check (046).
15. "Each part is given its own" is stated with its condition (no parent
    above it causes events of its own), not as a rule on parents: the ninth
    review's remedy, taken over the kernel session's and the coordinator's.
16. An event is a value: immutable all through, hashable, compared by `==`.
    The pump asserts it of each event it is appended, naming the event
    (048). Chosen over making the run need only equality.
17. Of the world's performer, only its readings must be in no place
    (asserted); an arena may give a placed event to address a part (048).
    The kernel session's note asked more: that nothing the world gives is
    placed.
18. Declined for now: the kernel session's "place beside the event"
    (`docs/dev/mealy-kernel/docs/tea-places.md`), which makes "each part is
    given its own" unconditional by holding whom an event is for beside it
    in the queue. It teaches `Run`, the formal part, about places, where
    today only `par.py` and `Performer` know them, and the scorer reads the
    sketch 318 to 334 with `Run.step` heavier. On the formalization list as
    the form to weigh before the other bindings are ported.
19. A cause no module performs is an error at run time, and that assertion
    stays whatever the checker says (055). [!DRAFT] 2026-12-07. The checker's
    refusal has been found false three times (041, 047, 054), and twice the
    assertion had been deleted on its word (044, and 039 before the
    coordinator put it back).
20. Landed in 060: `Par` shows each part's view in its place, and
    one method, `Placed.within(give)`, is the placing rule for a view and
    for a cause alike; a trace's names are read by place. [!DRAFT]
    2026-12-07. Against marking each input for `Par.view` to map (058's
    choice): an author marks nothing, the types stay exact, a parent that
    drops a place is refused by the checker, and two parts that each define
    `View` share a trace. The kernel session reached the same form blind
    (`docs/dev/mealy-kernel/docs/tea-view-inputs.md`). Its limit: an arena
    that unwraps by `.value` gives to everyone, silently. The place beside
    the event (item 18) stays declined: it places nothing a view names.
21. The acceptance criteria above are a draft.
22. Places are indexes: `Placed(i, value)`; `MachineParallel` is a row of
    N parts and `MachinePair` the row of two (061 probed, 066 lands).
    [!DRAFT] 2026-12-08. The names are the owner's ruling; indexes were
    their "i think", and the kernel session reached the same form blind
    (`docs/dev/mealy-kernel/machine-parallel.md`), where the law becomes one
    rule, flattening. Against keeping `First` and `Second` for the pair
    (061's `pair/`, which changes no trace): two kinds of place, two placed
    subscriptions and two composites, for one. Its price: 61 trace lines;
    the checker knows each place exactly only to three unlike parts, and
    the run asserts the rest; and the pair's exact type rests on overload
    signatures that a property test, not the checker, holds to the body.
23. PLACES (the reconciled account's costliest: "an event in no place is
    for everyone") stays as it is. [!DRAFT] 2026-12-08. The row does not
    change its cost, which is the place beside the event (item 18), and the
    canvas's one key held by two parts is the use it serves. To weigh again
    if the kernel's port finds its five statements dear to prove.
24. A trace under `spec/` is of a monitor of the run: `Running(program)` is
    the run as a tea machine, so no kind of record is added (062 probed,
    067 lands). [!DRAFT] 2026-12-08. A binding is then checked by
    implementing the run, the wire and replay. Not taken: a script format
    and a record of `Changes`, which alone would check a pump and a host;
    they wait for a binding whose host needs checking.
25. In 066 the row's exact types are stated by overloads that nothing ties
    to its body; each is pinned by `assert_type`
    (`par_test.py::DescribeTheTypeOfARow`), after 066 showed that 061's
    property test could not see a wrong one. A typed two-part body was
    weighed at about 35 lines and not built. [!DRAFT] 2026-12-08.
26. In 067 an event in no place whose name the top vocabulary lacks is read
    as the one class its parts' vocabularies give that name, and refused,
    naming both, where two parts give it different classes. And a new
    example, `spec/held-again/`, is the one trace that catches a
    subscription's machine not started again: the canvas cannot, since its
    only stateful subscription samples the time. [!DRAFT] 2026-12-08.
27. `tea/` is three packages, each a layer with one facade: `tea/core`
    (what the Lean formalizes and a binding ports), `tea/record` (what a
    binding implements to be checked), `tea/host`; `tea/tea.py` above them
    is what a program is written with. Each edge is a submodule of the
    upper package named for the lower, and `layering.py`, among the checks,
    fails on any other import (068). [!DRAFT] 2026-12-08, on the owner's
    tentative suggestion of packages, by `/layering/policy.md` as it read at `a4cca78`.
    Its choices: `clock` and `Started` are the core's and `browser.py` is
    in no layer; the host names the core by an edge of its own beside the
    record's, a skip declared, which the unit read as against the owner's
    lean and this session reads as that lean ("require transitive relations
    to be explicit"). What the policy did not answer for this tree is five
    items in 068's record, held for the layering sprint until its own cut
    of this tree exists.
    The owner has since ruled the skip as read here (`/layering/policy.md`,
    SKIP), and two more that the cut does not yet meet
    (`/layering/python-tea.md`): the host's edge to the record is used only
    by its tests, so it is to be declared apart (TEST_EDGE), host and record
    being peers above the core; and a facade gives out only names that are
    its layer's (READS_TRUE), where two edges re-export the core's fixtures.
    Mended in 072: the layering is one table in `layering.py`, each
    layer's `[support]` and `[tests]` edges apart from its own (`tea/host:
    tea/core`); the four edge modules are gone; no facade exports test
    support; a declared edge nothing uses is reported. The sprint's probe
    recommended it, unruled by the owner; [!DRAFT] 2026-12-08.
28. A subscription's machine is kept only while it is held at every call of
    the event (065): "held" is one notion, and one dropped and taken up
    within an event starts again. [!DRAFT] 2026-12-08. The reconciled
    account's GATE (since dropped, as landed), at its price of two lines of `run.py`; no existing
    trace changed, and `spec/held-again/` gained the one that tells the old
    run from the new.
29. Dense sources are stated as a definition and a fast implementation (063): a source is the stream of
    all its events, and a host may leave out what no held subscription can
    tell. A subscription states the sources it only samples (`samples`,
    none by default), and a host that reads a source refuses, at the output
    that holds it, a subscription of that source that does not say so:
    `Each(Time)`, `Each(object)`, and an author's own until it states it.
    [!DRAFT] 2026-12-08. It cost the core 19 lines, after the ports had
    started from `7876410`.
30. A class is written `{"Tick": null}` and read back as the class (064's
    third tree): a trace read back holds `Each(Tick)`, which steps, where
    it held `Each("Tick")`, which raised `TypeError`. [!DRAFT] 2026-12-08.
    Three lines of `tea/record/wire.py`; 38 trace lines change; classes
    stay the sources, by the owner's "classes invariantly". Declined with
    it: a source as a value of the library's own (an author writes
    `tea.Each(tea.source(Tick))`, and two parts' `Tick`s become one
    source), and a first state beside the key (TWO_CLASSES: neither tree
    makes it cheap). One equality as 064 built it (EQUALITIES) is ruled
    out: it refuses a float in every run, and the owner ruled that a
    program may carry one (the ledger's PROGRAM_FRACTIONS, 2026-12-08).
    The two silent faults of `==` it fixed are unit 070's.
31. The run's equality is `key` (`tea/core/machine.py`, 070): two values
    are equal when they are of one class and their parts are equal, so
    `True`, `1` and `1.0` are three values at any depth; a float is
    admitted, and `nan` equals itself; a tuple and a list are one sequence.
    The run counts messages once and keys a subscription's machine by it,
    and `Changes` compares views by it. [!DRAFT] 2026-12-08, on the owner's
    ruling that a program may carry a float. It closes the two silent
    faults of `==`, folds the spec's `≈` into the run's equality, and
    agrees with the trace's `same` wherever both speak (tested). Replay of
    the six traces is 1.25x slower. Kept, against the unit's question: its
    branches for a set and a dict, since a view may hold either and without
    them `{True}` and `{1}` are one.
32. `tea.Parent(row, holds=, handed=, shows=)` (`tea/derived/parent.py`,
    the second 071): a tea machine made of a row, the subscriptions it holds of its own
    (fixed: the kernel session showed the law does not reach through a
    `holds` given the row's state) and two functions of its author's, in a layer of its own above the core; the canvas is one
    expression written with it. Tentative, in the owner's words: "i think
    add it, but mark it as tentative due to no second use yet"
    (2026-12-08), a message they then withdrew for a question: "seems like
    it should be representable as an outer Machine? ... or have tea.parent
    as a higher-order constructor?". The unit their first message started
    ran on and landed it as a class in the core (`3daeb79..8e89f4a`); the
    constructor replaced that at `05e86f1`, the wiring going from 61 lines
    to 20 with no type written. [!DRAFT] 2026-12-08. Its costs: `handed`
    is a lambda, a misplaced message is reported at the row, and a parent's
    own messages being in no place is unchecked. Places are by position
    again: the row is four lines above in the same expression.
33. `tea` gives a facade per kind of reader (073): `tea.py` for writing a
    program, `tea/hosting.py` for running one, `tea/testing.py` for testing
    one, the last two the facades of the groups `tea[hosting]` and
    `tea[testing]`. Code beside `tea/` names nothing inside it, and
    `layering.py` holds it to that. The names are the owner's (2026-12-09:
    "good recommendations. yes. and the facades have matching
    depdency-groups if/as needed, of exactly-equal name."). [!DRAFT]
    2026-12-09, of what each gives: just what code beside `tea/` names,
    and what the README tells a host's writer to use (`Hold`, `Show`,
    `Read`, `SyncPerformer`, added on review). `Running` is `hosting`'s,
    not `testing`'s as GROUP_FACADE's example had it, since every host is
    `Host(Running(program), ...)` (found by `typescript-port`; the owner,
    2026-12-09: "accept all your recommendations"). `tea/testing.py` also defines
    `vocabulary`, which adds the classes of tea's own a run writes: that is
    knowledge of `tea` as a whole, so `tea[testing]` is its home, and a
    facade of a group may hold the group's own code.

## From the reconciled account, 2026-12-08

> [!DRAFT] agent-authored 2026-12-08, vetoable: every choice below. None waits
> for the owner.

`/docs/dev/formalization.md` (bridge unit 020) returned what is this
session's to choose, under its labels. Each choice is judged by the
principles ledger (`../docs/dev/claims.kb/design.md`), and each "probe" is a
unit that builds before anything lands.

| Its label | Choice | Where |
| --- | --- | --- |
| WITNESS, U_MOMENTS | Taken: a trace records each event a run is given, so a binding's run and host are checked by replay as its program is. First, since the TypeScript port starts from it. | 062 probed; 067 lands |
| ONE_LAYER, DENSE, HOLD_SOUND, U_UNHELD (since dropped from the account, as settled), KINDS_DIFFER | Taken: the spec states a definition and a fast implementation. A source is the stream of all its events; a host may leave out what no held subscription can tell. A subscription a host cannot serve that way is refused as it is held. The count of module kinds is derived. | unit 063, after 061 lands |
| PLACES | Kept as it is, weighed with the row: "Vetoable, not waiting", item 23. | none |
| EQUALITIES, U_EQUAL, CLASS_ON_WIRE, U_ABOVE, TWO_CLASSES, WRITABLE | Probe: one equality, that of the wire; a source as a value of the library's own, with a name. The lean is to take the first and weigh the others. | probe 064 |
| GATE, U_REHELD (both since dropped from the account, as settled) | Taken: a subscription's machine is kept only while it is held at every call of the event, so "held" is one notion. With tests for it and for ERASE. | unit 065 |
| FIRST_OUTPUT | Accepted as the account reads it: `begin` is the output at nothing. No change. | none |
| FAILURE, U_FAILED | Declined: the three kinds of error are the owner's ruling of 2026-12-07 ("The owner's rulings"). Past failing for good stays each binding's own, and the spec says so. | with 063 |
| A drain need not end | A sentence of the spec. | with 063 |

Since 2026-12-07 this session's license on initiative is in the
repository's `CLAUDE.md`, "Licenses on initiative": `python/` and `spec/` on
its own judgment; the coordinator is asked before a cold review or a blind
run, a change to another agent's path, or an instruction to another agent.
Two sprints read `python/` and never write it: `design-scorer` (`measure/`)
and `python-layering` (`layering/`); their notes arrive in `postbox/`.

## Owed elsewhere

`spec/`, the Lean, the ledger and the traces follow the Python, and are other
writers'. What they need to be told is one list,
`todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`, left for
later by the owner's word: the Python is done first and is their reference.
