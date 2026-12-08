# Claim ledger: generalizing MVC

2026-12-03. Notation: `Skill(llm-claims)`.

> [!@bukzor] 2026-12-03, sensatim: ideally every `+` and `!` is a stipulation.
> My testimony counts as one: it is believed only because I say so. Temporary
> stipulations, hypotheses, judgments and verdicts are marked `?+` or `?!`. They
> are open in the sense that they may close.

Facts about published systems are held from memory, and marked `?+` until they
are checked against sources. The facts about the sibling efforts (SIBLING_WORK)
were read from their prose, decision and finding files in `docs/dev/`. Four
checks were run on 2026-12-03, and all passed then: the kernel's `lake build`
and `lake test` (Lean 4.36.0), `uv run python replay.py` in `python/`, and
`pnpm replay` in `typescript/`.

> [!WARNING] 2026-12-07, the coordinator. This ledger states the design as it
> stood on 2026-12-04. Since 2026-12-05 the owner has been reshaping the design
> in the Python, with the session `python-rationalize`
> (`/python/.claude/rationalize.md`), and `/spec/` was rewritten on 2026-12-06
> to follow it. The Python is the reference (PYTHON_REFERENCE), and it settled
> on 2026-12-07 (PYTHON_SETTLED). Until the one pass that follows it
> (LEDGER_FOLLOWS), a claim below is revised only where the owner has ruled: so
> far, that a machine's inputs are events (LEVEL_DROPPED). A claim the Python
> contradicts carries a note that begins `// re-evaluate`, saying what the
> Python holds in its place and whether the owner has ruled:
> `grep -n '// re-evaluate' docs/dev/claims.kb/generalized-mvc.md`. The owner's
> rulings on the design since 2026-12-05 are quoted in that plan, under "The
> owner's rulings"; those that change this ledger's goals are filed below, and
> the rest are filed in that pass. What the Lean, the spec and this ledger are
> then owed is one list:
> `/python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`.

- MVC_GEN!: a generalization of MVC that can apply to any subsystem
  - DOMAINS!: intended applications: games, 3D programming, UI, embedded
    systems, CLI, networking (think: Erlang's BEAM), and shaders if they prove
    feasible and wise
  - SHADERS?+ <- DOMAINS MAP_SHADER V0_EXISTENCE: shaders are in scope; both of
    DOMAINS's conditions are met. Feasible: a shader is a machine stepped once
    per frame (MAP_SHADER), a mapping tentative until one is built. Wise: no
    claim here exists for their sake, so they cost the design nothing, and
    V0_EXISTENCE asks for proof per attribute, not per domain. Whether it is
    wise is the owner's to rule, and that ruling closes this.
  - V0_EXISTENCE!: at version zero, the attributes below need only proof of
    existence, not actual existence
  - FORMAL!: highly amenable to formal methods, and to informal reasoning
  - TEA_ALT!: a valid alternative to Elm's TEA
  - PORTABLE!: implementable in many languages, including Python, TS and C,
    possibly with some loss of compile-time type safety
    - SPECCED!: has a spec that implementations can easily be checked against
  - GOAL_ORDER! <- TEA_FIRST MVC_GEN ACCEPTANCE: there are three goals, closed
    in this order: TEA-first is complete (TEA_FIRST); we have a generalized MVC
    (MVC_GEN); it is practically useful. The keyboard demo (ACCEPTANCE) is
    evidence toward the first two before it is a thing to use.
  - TEA_FIRST?! <- TEA_ALT PORTABLE_VIA_TEA: work on TEA_ALT first: "if so,
    let's focus on TEA_ALT". The condition is PORTABLE_VIA_TEA. This is a
    tentative, good-enough stipulation, not a requirement. The owner confirming
    or replacing it closes it.
  - PORTABLE_VIA_TEA?! <- TEA_ALT PORTABLE: solving TEA_ALT largely yields
    PORTABLE too. This is the owner's conjecture, and PORTABLE_FROM_TEA_ALT is
    the agent's answer to it. A binding in a third language, written from the
    TEA spec alone, would close it.
  - TS_LIBRARY!: `@bukzor/tea`, the TypeScript library that `SPEC.md` specifies,
    was wanted and will probably be wanted again, and it is not the primary goal
    today. It was asked for so that `my-own-shadertoy` could take it as a
    dependency, and so sidestep the owner's confusion and dissatisfaction with
    how that app connects the impure world to pure functions.
  - SPEC_FORM!: the owner cannot read Lean at present, and Python is what they
    truly understand. The spec is therefore prose plus replay-traces, with a
    readable Python implementation beside it.
  - PYTHON_REFERENCE! <- SPEC_FORM: the design is worked out in the Python
    first, and the formalization follows it. The owner, to the session
    `python-rationalize` on 2026-12-06, of the Lean, the spec and this ledger:
    "leave tht for later and get it done in python. The pyhthon will be
    referrnces for the formalization process when making the policy/design
    updates." The spec was rewritten to the Python that day, on their word:
    "let's update, retcon the spec. it will be useful for formalization
    handoff?"
  - LEDGER_FOLLOWS+ <- PYTHON_REFERENCE: while the Python moves, a claim here
    that it contradicts is marked `// re-evaluate` and stands unrevised. The
    Python also holds choices of agents that the owner has not ruled on, which
    its plan lists under "For the owner", so a contradiction is a question for
    the owner and no ruling. A claim the owner's ruling settles is revised at
    once; the rest are revised in one pass, when the Python's session hands
    over.
    - PYTHON_SETTLED <- PYTHON_REFERENCE: the Python settled on 2026-12-07, at
      `22d1c79`. Its plan's "done when" is met: a fourteenth review, cold, found
      nothing worth a unit
      (`/python/.claude/rationalize.kb/2026-12-07-056-fourteenth-review.md`),
      and the checks of `/python/README.md` pass there. Its session handed its
      list to the coordinator that day. The one pass is made from
      `/docs/dev/formalization.md`, which reconciles two accounts of the design
      written blind, one from the code and one from the owner's words, the spec
      and the kernel. Reconciled on 2026-12-08: of the 155 claims of the two, 77
      both make, 18 both make and differ on, and the rest are sorted in the
      bridge plan's unit 020. Where this ledger and that account both state a
      law, the account is current until the pass.
    - TEA_REWRITTEN <- PYTHON_SETTLED KERNEL_RELATION: the kernel's `Tea/`
      library of 2026-12-04 is removed, and `Tea/` is written anew from that
      account, in three stages (the bridge plan's unit 023). Stage 1, what does
      not turn on places, is in the build since 2026-12-08: a program's
      equivalence, the run's congruence, that a run gives nothing at an event of
      no source held, thinning for a `Sampled` in no place, and the run as a
      term of the kernel. Each is a sentence with its theorem's name in
      `/docs/dev/mealy-kernel/docs/tea.md`. Stage 2, the row and the pair, the
      same day: the pair is the kernel's `par`, a row is a tree of pairs, a part
      of a row may be replaced by an equivalent one, a subscription in its place
      does nothing at an event of another place, and the run of a row is its
      parts' runs side by side. Stage 3, the traces replayed, is owed. Nothing
      of the account was found false. -- certified(cd docs/dev/mealy-kernel &&
      lake build && lake test), rerun by the coordinator on 2026-12-08 at each
      stage.
  - ACCEPTANCE!: the owner wants to see something resembling
    `my-own-shadertoy`'s keyboard-input problem resolved by one or more
    well-founded instances of this design, rooted in the rigorous Lean and
    implemented in readable TypeScript. Believability and usability matter more
    than fidelity: if the owner can believe the problem is solved, and then use
    that proof of existence to solve it in fact, that is hearty acceptance. The
    keyboard case is wanted in addition to Elm's counter-plus-HTTP example
    (V0_PLAN): two demos are evidence against overfitting, so counter-plus-HTTP
    is owed.
  - KEYBOARD_PROBLEM! <- ACCEPTANCE: the problem, as read from the code on
    2026-12-02. `apps/bukzor-shadertoy/src/pages/canvas/keys.ts` turns a
    key-down into a command (toggle, resume, step, help) and stops at
    `run(command)`, whose body is a todo. Nothing carries the command to the
    pure `update` and `view` that `./app` exports, and nothing carries their
    result to the frame loop that draws the shader.
- MACHINE+ <- MVC_GEN: a subsystem is a Mealy machine (output depends on state
  and input) whose effects are data, interpreted by a separate runtime. Declined
  alternative: frameworks whose callbacks perform I/O directly. -- ontology:
  machine, runtime, pump, state, init-fn, step-fn
  - PUMP <- PURE_STEP: a machine never calls its runtime, since step-fn performs
    no I/O and its effects are data. The smallest runtime is therefore a pump: a
    caller's loop that feeds step-fn and hands on what it returns. A machine
    embeds in firmware, a game engine or a C library with no framework around
    it, and a runtime that owns the program's entry point, as Elm's does, is one
    pump among others.
  - HOST_GENERIC! <- PUMP: a goal for the part of a runtime that meets the
    world, which the Python calls a host: "make the host entirely generic.
    Eventually, before we're '1.0', the host should need no program-specific
    code, or at most modular, reusable code. With the number of 'kinds' of
    module minimized (ideally, zero)." Said to `python-rationalize` on
    2026-12-06.
    - HOST_KINDS! <- HOST_GENERIC: of a brief that named "the one kind" of host
      module: "this phrase makes me nervous. I'd rather that you/they determine
      the natural number of module-kinds from first principles, then work to
      minimize them. The *ideal* number is zero, although i can't imagine how
      that could happen." And, of a reader as a second kind: "tell me: how come
      a reader isn't a 'performer of a read' ?" The owner, to
      `python-rationalize` on 2026-12-06. The count the spec derives is the
      account's KINDS_DIFFER: one kind, a performer, and one property, giving
      before it returns.
  - MACHINE_REGISTERED!: a part that holds no state is a function. What is
    registered with the runtime, by an explicit call, is a machine; an
    annotation is a later, optional layer.
  - PART_MACHINE! <- MACHINE_REGISTERED: a part that holds state and is wired by
    hand inside a program is a machine. The owner first answered "I think it's
    *better represented* by a Machine, but I could be wrong", then walked
    `python/canvas.py`'s clock and help, written that way, on 2026-12-04, and
    ruled that they "look good". On the same walk the separate shape for a
    program went: "the intent was to unify such that we could get down to 'one
    thing'".
  - PART_NO_WORLD! <- PART_MACHINE: every machine has subscriptions, its demand
    on its inputs, and a part's go to whoever supplies its inputs, which is the
    machine that holds it. Only the registered program's reach the world. The
    owner, on the walk of 2026-12-04: "this makes Machines automatically
    composable -- a larger machine's subscriptions must be a superset of its
    components'."
    - PART_DEMAND+ <- PART_NO_WORLD: "superset", made exact by the walk's agent:
      a parent's subscriptions hold each child's, translated to the parent's
      messages, except what the parent supplies itself. It is a candidate law
      for the Lean.
  - MACHINE_TERMS!: the owner's two terms. A "mealy machine" is a state and a
    step. A "tea machine" is that with a view and subscriptions, and is what a
    program is: "i'd term those 'mealy machine' versus 'tea machine'". Said to
    `python-rationalize` on 2026-12-06.
  - PURE_STEP <- MACHINE: a Mealy machine's step is a function of state and
    input, so step-fn is total (defined for every input) and deterministic. It
    never reads a clock, entropy or I/O. Time arrives as input; randomness is a
    seed kept in state or entropy supplied as input.
  - CHECK_BY_REPLAY+ <- SPEC_FORM SPECCED PORTABLE ROLLBACK: an implementation
    is checked by replay. What a machine was given is recorded and given again,
    to the same implementation or to another, and what it returns is compared
    exactly. One recorded run then checks an implementation in any language, and
    a failure reproduces. Declined alternative: comparison within a tolerance,
    under which two implementations drift apart while both pass. The cost of
    exactness is FLOAT_REPLAY.
  - PRIOR_ART?+: TEA, gen_server, sans-IO protocol libraries, Lustre and
    fixed-timestep game loops all share the Mealy shape. Only TEA, sans-IO and
    Lustre also keep effects as data: gen_server callbacks and typical game
    loops perform I/O inline.
  - PRIOR_ART_HONOR! <- PRIOR_ART: of the principles that the prior art shares
    and this design does not honor: "we should strongly consider honoring them,
    especially where it move runtime indeterminism to type-checks." Said to the
    session `python-formalized-for-tea` on 2026-12-07. Which principles those
    are is that session's reading, checked against the tree alone:
    `/python/.claude/postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md`.
  - HINDERING_PRINCIPLES! <- PRIOR_ART: of this design's own principles, where
    one hinders it: "consider cost/benefit of dropping or pushing to a
    deeper/higher level of abstraction. we can lean on prior art to find a range
    of other options." Same session, same day.
  - CONCERN_LEVEL!: "Bringing higher-level concerns into a lower-level system
    that can already be addressed at a higher level is not an addition of
    capability; it's a conflation of responsibility. You must distinguish 'no
    story for' into two groups: 1) not built yet 2) missing support." Same
    session, same day.
  - TLA_MAP?+: init-fn and step-fn correspond directly to TLA+'s Init and Next
- IO+ <- MACHINE: every input port is an edge, and every output port is an edge
  or a level -- ontology: edge, level, edge-input, edge-output, level-output,
  port, view-fn, reading, correlation-tag
  - CARES!: "What I care about: formalism is rigorous and simple, implementation
    is useful and usable." The owner, to `python-rationalize` on 2026-12-07,
    when it listed four choices about composition as rulings it waited for:
    "None of these are things i care about directly."
    - CHOICES_REPORTED+ <- CARES: a design choice is made by the agent whose
      path it is, judged by those two sentences, and reported. It stands unless
      the owner vetoes it, and it does not wait for them: "vetos are not, by
      default, items 'waiting for you'" (the owner, the same day).
  - LEVEL_DROPPED!: "yes, it seems like we're dropping 'level' as a concept.
    we've generalized the same idea in our Sampled subscriptions, which the core
    tea system need not know about". The owner, to the coordinator on
    2026-12-07, asked to rule on the Python's having no level-input.
    - SAMPLED_OUTSIDE_CORE <- LEVEL_DROPPED: in the Python the core names no
      sampling. `Sampled` is defined in `python/tea/sampling.py` as one
      subscription among others, and the machine, the loop, the pump and the
      host hold no mention of it. --
      certified(`grep -n -E 'Sampled|sampling' python/tea/machine.py python/tea/loop.py python/tea/pump.py python/tea/host.py`:
      no match, 2026-12-07)
      - // one part of the core exists for sampling all the same: the host reads
        each dense source (one with more readings than a program could take)
        just before every event it gives (`Read`, `spec/README.md`, "The host").
        That is the agents' choice, unruled: the Python's plan lists it for the
        owner (`python/.claude/rationalize.md`, "For the owner", 1).
    - LEVEL_OUTPUT_NAME? <- LEVEL_DROPPED: does the word go for outputs too? The
      ruling answered a question about level-inputs, and its words are wider:
      "'level' as a concept". A view and the subscriptions are still current
      values, functions of state, which this ledger calls level-outputs, and
      RECONCILIATION is written in that word. The owner saying whether they keep
      the name closes it.
    - SAMPLING_DECLARED! <- LEVEL_DROPPED: the time on every event is rejected
      "as a special casing workaround". Wanted is "a generic solution for this
      and other, similar prroblems": "a declarative edge configuration", whose
      meaning is a machine, while "the engine implements such things 'in
      hardware' -- think oscilliscope settings pre-processing raw voltage." And
      of a host's clock: "smells of treating time specially again. 'clock'
      should be treated as just one of innumerable edge-sources." The owner, to
      `python-rationalize` on 2026-12-06, sensatim but for the quotes. READINGS
      is what was built from it.
    - READINGS+ <- LEVEL_DROPPED PURE_STEP SPEC_D4: a value that is always
      current (the time, a viewport's size, a gamepad's axes) reaches a machine
      as events, its readings, given by a subscription the machine holds. A
      subscription that samples hands a reading over in one message with the
      event it was taken at, so `update` has the key-down and the time at it in
      one call. A read that is an act (it can fail, takes time, or changes what
      it reads: a file, an HTTP fetch, a draw of entropy) is a cause instead,
      and its result is one more event. Sampling is a kind of subscription and
      no kind of input, because it is not particular to time or to any source.
      The owner, to `python-formalized-for-tea` on 2026-12-06: "there are in
      general many events that *can* send edges much more quickly than we care
      to process them, and so sampling is not particular to time". The mechanism
      is the spec's: `spec/README.md`, "Events and sources" and "Mealy machines
      and subscriptions".
      - This answers the TEA spec's D4 (SPEC_D4) with the "something lighter"
        than a read command: a sampled reading reaches `update` with its event,
        where a read command's reply reaches it one message later.
  - INIT_READS_WORLD!: `init` should not have to guess: it should be able to ask
    for the world data it needs.
    - INIT_AT_STARTED+ <- INIT_READS_WORLD READINGS: how `init` asks. It gives
      only a first state, which reads nothing and causes nothing, and starting
      is an event, `Started`, which every host gives first. A program that needs
      the world to start holds a subscription that gives it readings at that
      event, and starts from them in `update`: `Sampled(Time, at=Started)` would
      give the time at the start, which no test or trace holds yet. The owner
      had rejected a `start` beside `step`, "I dislike the "start" idea. It
      seems to me it can't be minimal.", and was asked on 2026-12-06 whether
      starting as an event differs from it: "I do agree, yes." The Python's
      ledger states it as STARTING_IS_AN_EVENT.
  - SHAPE <- MACHINE EDGE_LEVEL NAMED_PORTS INIT_AT_STARTED
    VIEW_IS_LEVEL_OUTPUT: a machine's functions' signatures, each fixed by the
    kinds of its ports:
    - init-fn : () → state. The first state reads nothing and emits nothing;
      what a machine does at the start, it does at the started event
      (INIT_AT_STARTED).
    - step-fn : (state, edge-input) → (state, [edge-output]). Each edge-input
      matters, in order, so each gets one call. An edge-output is an occurrence,
      so it belongs to the transition that emits it.
    - view-fn : state → level-output, one view-fn per level-output port, the
      subscriptions among them (VIEW_IS_LEVEL_OUTPUT). A level-output is a
      current value, so it is a function of the current state, computable at any
      moment.
  - EDGE_LEVEL+ <- READINGS: an edge port carries occurrences that each matter,
    exactly once and in order. A level port carries a current value, where
    intermediate values may be skipped. Every input is an edge-input, a value
    that is always current included (READINGS); every output is an edge-output
    or a level-output.
  - EDGE_LEVEL_FIT? <- EDGE_LEVEL: does every port fit its kind well? Nothing
    has tried one that fits poorly, such as pointer movement, a source denser
    than a machine can take, or a stream with backpressure. Such a port written
    as a machine, with what each encoding costs, would answer.
  - SOURCE_PORTS <- READINGS: how a machine takes a source is its subscription's
    choice, not the source's. One keyboard can be held both ways: each of its
    key-downs, and which keys are held, read at each frame.
  - MVC_SPLIT+ <- DECODE_IN_PROGRAM: classical MVC's controller splits in two.
    Turning a device's raw input into an event any program could use (a key-down
    carrying its key) is an adapter's. Turning that event into the program's own
    commands, and applying them, is step-fn's.
  - DECODE_IN_PROGRAM!: decoding input into a program's own commands is too
    coupled to the program to exist statically in the runtime, which is meant to
    be reused across programs.
  - KEYMAP_IN_PROGRAM! <- KEYBOARD_PROBLEM: in the canvas, the key handler and
    the help text belong in the program. The keymap belongs in the pure part,
    turning a raw key-down into a command, and the help lines come out of
    `view`, computed from the keybinds as data. A help overlay that is one
    boolean is not convincing.
  - VIEW_IS_LEVEL_OUTPUT <- EDGE_LEVEL: TEA's view and subscriptions are both
    level-outputs. Subscriptions are a view whose audience is the runtime.
  - SOURCES_NAMED! <- VIEW_IS_LEVEL_OUTPUT: `subscriptions` defines where a
    program's edge-inputs come from, and the spec states the rule. Every source
    of edge-inputs is named by an output of the program, a subscription: a
    program is given an event only while it holds a subscription that gives it,
    an outside source's and the result of what it caused alike. No adapter is
    wired that the program did not ask for, a key adapter included; a canvas
    whose `subscriptions` returns `[]` reads as one where no key can arrive. The
    rule is the spec's "A program", and the account's RUN, step 3.
  - NAMED_PORTS+: each level-output port has its own view-fn, so the runtime can
    compute each at its own rate (audio at 48 kHz, video at 60 Hz).
  - REQ_RESP <- PURE_STEP EDGE_LEVEL DATA_PORTS: step-fn cannot wait for an
    answer, so a request is an edge-output that only causes, and its result, if
    it has one, is one more edge-input, given as any other is: where a
    subscription held gives it (SOURCES_NAMED). Nothing pairs a result with its
    cause; a machine that must tell two results apart has its cause carry a
    name, as data, that the result echoes. The owner, to `python-rationalize` on
    2026-12-06: "I suspect that a command is doing double-duty: causing an event
    plus a one-time subscription to its result. In other words, subscriptions
    are 'for commands' that we don't request. If we split these duties ... we
    don';t need to (necessarily) subscribe to seeing the result of an event we
    caused." What was decided from it is the Python's ledger's CAUSE_ONLY_CAUSES
    (`/python/docs/dev/claims.kb/design/architecture/a-cause-only-causes.md`).
    gen_server's call and TEA's Cmd Msg tagger pair a result with its request
    for the author.
    - INLINE_AWAIT! (todo) <- REQ_RESP: "I do want to *eventually* support a
      fast-path for events that can be caused then "awaited inline", as it were.
      But it seems to be causing problems to try to put it in now, so let's just
      save it as a future improvement." The owner, to `python-rationalize` on
      2026-12-06, of a result needed within the turn that caused it. The
      Python's ledger holds it under the same label.
  - DATA_PORTS <- CHECK_BY_REPLAY EDGE_LEVEL SPEC_FUNCTIONS: every value on a
    port is first-order data, holding no function and no handle to one.
    Recording and replay need equality, hashing and serialization of every such
    value, in every language, and first-order data has all three with no
    discipline asked of the author. TEA-style commands that hold a
    reply-building function lack them: a spike found those compare equal only
    while every mapper is a named module-level function, a discipline no type
    enforces, and they have no hash or JSON form. Its cost: a level-output that
    offers interactions (a DOM tree with click targets) names each resulting
    edge-input as data, where Elm's Html holds a function. What a value is, and
    how one is written in a trace, are the account's VALUE and WIRE: an event is
    an instance of its own class, a frozen dataclass, written under the class's
    bare name (the Python's ledger, EVENT_IS_A_VALUE). The Python asserts it of
    each event, message and subscription; of a view or a cause, only the writing
    of a trace refuses what is no data.
  - ~~LEVEL_INPUT_ENCODING~~ <- REQ_RESP SPEC_D4: replaced by READINGS under
    LEVEL_DROPPED, 2026-12-07. It held a current value as a level-input, sampled
    atomically with each step-fn call, beside the edge round trip for a read
    that is an act. A sampled reading keeps what the level-input gave, the value
    in the same call as the event that needs it, and puts the sampling in a
    subscription, where its settings are the program's to state.
  - OFFERS+ <- DATA_PORTS EDGE_LEVEL: a machine may expose a level-output port
    named `offers`, listing the edge-inputs it accepts in its current state.
    step-fn stays total (PURE_STEP), and the runtime drops an edge-input that is
    not offered when it would be delivered. Generators of input sequences, for
    property tests and model checking, draw from this port, as a checker of TLA+
    explores only enabled actions. A level-output that offers interactions, such
    as a DOM tree with click targets, is this port's domain-specific form.
- COMPOSE+ <- IO: machines compose through two operators that nest -- ontology:
  lockstep, interleaved, group, member, mailbox, schedule, route
  - COMPOSE_OPERATION!: "make composition of tea machines an operation with a
    congruence law", and "the two-asker probe before any composition operator is
    designed". Said to `python-formalized-for-tea` on 2026-12-07. The plan is
    `/python/.claude/todo.kb/2026-12-07-000-Composition-is-an-operation.md`.
    - PAIR_AND_PARALLEL! <- COMPOSE_OPERATION: two machines side by side are a
      `MachinePair`, and `MachineParallel` is a row of N parts, proved equal to
      a tree of pairs. In the Python since `aabeb8b`, 2026-12-08, where the pair
      is the row of two. The owner, to the kernel session on 2026-12-08, of the
      pair, first named for the kernel's `par`: "let's rename it to RunPair
      (intent, the prefix maches the "run one" function) and plan a RunParallel
      that extends it to N arguments, with a proof comparing it to a tree of
      pairs", and then "what's the name of the singular form of Par? Machine? If
      so, the suggested names would be MachinePair, MachineParallel". The
      singular is `Machine`. Quoted in
      `/docs/dev/mealy-kernel/machine-parallel.md`.
      - PLACES_AS_INDEXES <- PAIR_AND_PARALLEL: places are indexes, of a pair as
        of a row. "places become indexes, i think. it might simplify to make
        MachinePair match that in that aspect?" The owner's, the same day, and
        tentative in their own words. The two things that would close it are
        both in, and the Python's session chose indexes on them. The type
        checker still gives each index of a row its own part's message type:
        each overload is stated by `assert_type`,
        `par_test.py::DescribeTheTypeOfARow`, since a wrong overload passed
        every other test. And the law stated both ways: as indexes, a reader
        meets one vocabulary of places and one rule for any tree, and the pair
        needs no definition of its own; as two places named for the pair alone,
        two vocabularies and a law for trees of pairs only. A renaming of places
        remains either way. The kernel session recommends indexes
        (`/docs/dev/mealy-kernel/machine-parallel.md`).
      - ROW_IS_TREE <- PAIR_AND_PARALLEL PAR_IS_KERNEL_PAR: a row of n + 1
        parts, placed by index, is equivalent to the pair of its first part and
        the row of the rest, behind a pure renaming of places before and after
        (`row_succ`); a row of one part is that part renamed (`row_one`); and a
        part of a row may be replaced by an equivalent one (`row_congr`, from
        the pair's congruence by induction). A row of n + m parts is the pair of
        the row of its first n and the row of its last m (`row_append`);
        flattening at an index follows from it by hand, and is not one theorem.
        -- certified(cd docs/dev/mealy-kernel && lake build), `Tea/RowLaws.lean`
        and `Tea/RowAppend.lean`, rerun by the coordinator on 2026-12-08.
        - ROW_RUN <- ROW_IS_TREE RUN_OF_PAR: the run of a row is its parts' runs
          side by side. It is proved of a row of any length as one theorem
          (`Run_row`, `Tea/RowRunLaws.lean`), stated as the Python's test states
          it, so no lemma that a run commutes with a renaming of places is
          needed. It alone rests on Lean's axiom of choice. That what follows a
          part's output is given in its place (VIEWS_PLACED) is no matter of the
          tree, and its premise is the host's, of a row as of a pair. --
          certified(cd docs/dev/mealy-kernel && lake build), rerun likewise.
    - PAR_IS_KERNEL_PAR <- COMPOSE_OPERATION EDGE_AS_OPTION KERNEL_CONGRUENCE:
      composition by position, as the Python probed it (`MachinePair(a, b)`:
      messages and causes placed at index 0 or 1, states paired), is the
      kernel's `par` between two pure functions, under EDGE_AS_OPTION. Its
      congruence is therefore inherited: if a ≈ a' and b ≈ b' then
      MachinePair(a, b) ≈ MachinePair(a', b'), with the view and the
      subscriptions inside ≈, and with no premise about the host. That each part
      is given its own results does rest on the host: performing commutes with
      placing. -- certified by the kernel session
      (`/docs/dev/mealy-kernel/docs/tea-par.md`, whose appendix passed
      `lake env lean` on Lean 4.36.0, 2026-12-07)
      - ROW_IS_LOCKSTEP <- PAR_IS_KERNEL_PAR LOCKSTEP CLOSURE NEST: the
        operation the Python has is this theory's lockstep operator with no
        wiring between its members. A row is the kernel's `par` over ports that
        are absent or present at each tick (EDGE_AS_OPTION): at a message one
        part steps, and the rest are given nothing. Of it CLOSURE holds (a row
        is a tea machine), NEST (a row holds rows) and SUBSTITUTION, as the
        account's PAR, PAR_ASSOC and PAR_CONGR, and ROUTE is its places.
        Unbuilt: members wired to each other, which is LOCKSTEP's wiring within
        a tick and all of INTERLEAVED.
      - PAR_LANDED <- PAR_IS_KERNEL_PAR: the pair as it landed
        (`/python/tea/par.py` at `fce78ca`) keeps that shape, and the congruence
        holds exactly as the spec states it. That a placed subscription hands an
        event in no place to its machine as itself does not touch the law. That
        each part is given its own rests on a premise about the program's
        performer, which nothing checks: a module gives what follows a cause
        through the `give` handed with that cause. A module that keeps a `give`
        misplaces later results (tested in
        `/docs/dev/mealy-kernel/docs/tea-thinning.faults_test.py`). Of the
        world's performer the premise is that what it gives is in no place. --
        certified by the kernel session
        (`/docs/dev/mealy-kernel/docs/tea-run.md` and `tea-thinning.md`,
        2026-12-07)
      - PARENT_CAUSES <- PAR_LANDED: each part is given what follows its own
        causes and those of no part beside it, and, where no parent above it
        causes events of its own, nothing else. A parent written by hand that
        holds a pair and causes events itself has its results handed to every
        part beneath it that holds their class (tested in
        `/docs/dev/mealy-kernel/docs/tea-run.par_run_test.py`). The spec states
        the sentence with that condition, the choice of the Python's session
        (its unit 046, CHOICES_REPORTED). A rule on such parents,
        `MachinePair(own, MachinePair(a, b))`, which the kernel session and the
        coordinator recommended, was declined: no type relates a machine's
        messages to its causes, so the rule would be a premise nothing checks.
      - PYTHON_PRICE <- PAR_LANDED: composition in the Python rests on nine
        things nothing checks, where the kernel has each by construction (the
        table in `/docs/dev/mealy-kernel/docs/tea-places.md`). Four stay
        premises in every form the kernel session found: a module gives what
        follows a cause through the `give` handed with it, better read as a
        definition; the two rules on a parent written by hand, unless every
        parent is an operator, which for one canvas is a worse trade than two
        sentences; `==`, since Python has no equality both strict and
        structural; and that functions are pure and total and events are values.
        - PLACE_NOT_TYPE?+ <- PYTHON_PRICE: a place as a type, as in the kernel,
          is not affordable in the Python: it needs a type per cause for its
          result, which the Python's plan removed early. Held by the kernel
          session, unsketched; a form an author would rather write would refute
          it.
        - PLACE_BESIDE?+ <- PYTHON_PRICE PARENT_CAUSES: the least form found in
          which more holds by construction: whom an event is for is held beside
          it, and no event is wrapped. Then a parent's results are its own, so
          PARENT_CAUSES loses its condition; no reading can be in a place; and
          "at any depth" goes. Sketched with the authors' files and the traces
          unchanged (`/docs/dev/mealy-kernel/docs/tea-places.sketch.patch`; the
          coordinator reran it: pyright clean, 72 tests). It costs 34 lines net,
          `run.py` learns of places, and the scorer reads 318 to 334 with the
          heaviest part no lighter. Held by the kernel session, for when the
          Python next settles and before the other bindings are ported. Declined
          by the Python's session, whose choice it is (CHOICES_REPORTED), on
          2026-12-07: it teaches the run about places, and by itself it places
          nothing a view names (VIEWS_PLACED).
      - VIEW_INPUTS_UNPLACED <- PAR_LANDED DATA_PORTS: a view names the event
        its button gives, as data, in no place, and an event in no place reaches
        every part that holds it. So a pair that shows its parts' views bare
        gives one click to both parts: at `8eab863`, where the pair placed
        messages, causes and subscriptions and no view,
        `MachinePair(Counter(), Counter())` showed `(1, 1)` after one click of
        the first's "+". Found by counter-plus-HTTP, whose own pair escaped it
        only because one part holds `Increment`
        (`/python/.claude/rationalize.kb/2026-12-07-057-counter-plus-http.md`).
        Elm's answer is `Html.map`. Mended by VIEWS_PLACED.
        - VIEWS_PLACED+ <- VIEW_INPUTS_UNPLACED CARES: a row shows each part's
          view in its place, a pair's as `(Placed(0, v0), Placed(1, v1))`, and
          one method is the placing rule for a view and for a cause alike. So
          the law is one: what follows a part's output, a cause or a view, is
          given in its place. Chosen by the Python's session on 2026-12-07 (its
          plan's "Vetoable, not waiting", item 20), over marking each input for
          the pair to map: an author marks nothing, the types stay exact, a
          parent that drops a place is refused by the checker, and it settles
          VOCABULARY_COLLIDES by reading a trace's names by place. The kernel
          session reached the same form blind, and checked in scratch Lean that
          the kernel's `par` cannot have the fault
          (`/docs/dev/mealy-kernel/docs/tea-view-inputs.md`). Two probes weighed
          it on eleven hard cases
          (`/python/.claude/rationalize.kb/2026-12-07-059-views-in-their-places-with-the-walk-kept-once.md`).
          Landed on 2026-12-08 (`483190f`): 17 lines of two traces changed, in
          views only, and `tea/` reads 355 on the scorer with a fixture renamed
          as test support. Pinned by
          `it_counts_a_click_of_the_firsts_plus_in_the_first_alone` in
          `/python/counter_test.py`.
          - VIEWS_PLACED_PREMISE <- VIEWS_PLACED PYTHON_PRICE: one more thing
            nothing checks: whoever shows a placed view gives what it names
            through the `give` the method handed it. One that unwraps the place
            by hand gives to every part, silently
            (`it_counts_it_in_both_if_the_arena_unwraps_by_value_unchecked`,
            there). No form the kernel session weighed removes one of
            PYTHON_PRICE's nine; this adds one and widens another.
      - VOCABULARY_COLLIDES <- PAR_LANDED DATA_PORTS: two parts written apart
        cannot share a trace where each defines a class of one bare name:
        `vocabulary(ask, canvas)` raises, both defining `View` (the same probe).
        VIEWS_PLACED settles it for parts joined in a row; where a parent
        written by hand unwraps two such views, reading them back is refused.
    - RUN_CONGRUENT <- PAR_IS_KERNEL_PAR: if a ≈ a' then Run(a) ≈ Run(a'), where
      `Run(p)` is the pure part of the pump (`/python/tea/run.py`): a mealy
      machine over events that holds the program's state and its subscriptions'
      machines. The proof is direct. At one tick per event `Run` is no `loopD`
      around the program, which is stepped once per message. --
      certified(`lake env lean docs/tea-run.RunCheck.lean`, from
      `docs/dev/mealy-kernel/`: no error, and `runOf_congr` depends on `propext`
      alone; rerun by the coordinator 2026-12-07)
      - RUN_OF_PAR?+ <- RUN_CONGRUENT PAR_LANDED: the run of `MachinePair(a, b)`
        is its parts' runs side by side, each on its share of the events, with
        the outputs merged. Held by the kernel session, which tested it on 4000
        event lists; a proof would close it. The spec states it as tested
        (`184cf4e`).
    - THINNING <- RUN_CONGRUENT PAR_LANDED: a subscription's machine may be
      stepped at the events of its sources alone, and its run is the same. An
      event of a source is an instance of it, in no place or in places at any
      depth. True of `Each`, `Sampled` and `InPlace` at any nesting, where no
      source is itself a place class. --
      certified(`lake env lean docs/tea-thinning.SkipCheck.lean`, from
      `docs/dev/mealy-kernel/`: no error, and `run_filter` depends on `propext`
      alone; rerun by the coordinator 2026-12-07)
      - THINNING_SAMPLED?+ <- THINNING: the lemma the formalization owes for
        `Sampled` (a run on the full stream equals a run on the stream with only
        the reading just before each event) holds over readings in no place,
        which is where a host's readings are. Read at any depth it is false: a
        placed reading may be kept for the one the subscription sees (tested).
        Held by the kernel session, by hand; a proof would close it.
  - INTERLEAVED+ <- ROUTE: an interleaved group is a set of actors. Edge-outputs
    are wired to other members' edge-inputs by address, and supervision is the
    runtime's policy when step-fn fails. The group's state holds its members'
    states and one mailbox per member. Its edge-inputs are its members'
    edge-inputs tagged by route, and its level-output is its members'
    level-outputs keyed by route. An edge-output that a member addresses to
    another member is appended to that member's mailbox; any other leaves the
    group tagged with its route.
  - LOCKSTEP+: a group of machines advances together on a shared tick. Wiring
    one member's output to another's input takes effect within the same tick,
    along a graph with no cycles; any cycle passes through state and is delayed
    one tick (Lustre's pre). The wiring is fixed when the group is built; things
    that come and go, such as a game's entities, are data in state.
  - CLOSURE <- INTERLEAVED LOCKSTEP SCHEDULE: a group is a machine, under either
    operator, which is what lets the design apply to any subsystem. A lockstep
    group is one whose state is its members' states and whose step-fn runs each
    member's once per tick. An interleaved group is one because INTERLEAVED
    gives it a state and ports, and SCHEDULE makes its step-fn a function.
  - SCHEDULE+ <- INTERLEAVED PURE_STEP CHECK_BY_REPLAY: which member next takes
    the head of its mailbox is an edge-input to the group, supplied from
    outside. The group's step-fn is then deterministic, a replay-trace records
    the schedule, and TRACE_EQUIV, which quantifies over every input sequence,
    covers every schedule, as IOA's interleaving semantics does. Declined
    alternative: a fixed delivery policy inside the group, which hides every
    other schedule from checking. Such a policy is a small machine upstream that
    emits the schedule.
  - NEST <- CLOSURE: both operators yield a machine, so they nest in either
    order to any depth. Examples: a lockstep game simulation inside interleaved
    networking; a microcontroller control loop alongside interleaved comms.
  - WIRING+: wiring declared once replaces TEA's hand-written wrapping of child
    messages
  - ROUTE <- WIRING DATA_PORTS REQ_RESP: a result has to reach the part that
    caused it at any depth of nesting, and no function crosses a port. So wiring
    attaches a route, a first-order path, to each edge-output a child emits, and
    what follows that edge-output is given under the same route. In a row the
    route is the part's index: a cause placed at an index is performed as the
    cause inside it, and what follows is given at that index, at any depth (the
    account's OUTPUT_PLACED). A route tells parts apart and no more: two results
    of one part reach it alike (REQ_RESP).
  - CYCLE_CHECK+ <- LOCKSTEP: Lustre detects cycles in lockstep wiring at
    compile time. Where the wiring language has a single feedback form that
    includes the delay, a cycle without delay cannot be written, and no check is
    needed. Elsewhere, in Python and TS, a binding checks for cycles when the
    group is built.
- RECONCILIATION+ <- IO COMPOSE: how the runtime keeps a level-output current,
  and what that makes of restarts and resources -- ontology: reconcile
  - RECONCILE <- EDGE_LEVEL: a level-output is a current value, so the runtime
    realizes it by reconciliation: compare the latest level-output with what is
    currently in place, then apply the difference. Instances: VDOM diffing,
    immediate-mode redraw (the trivial reconciler), GPIO register writes,
    Kubernetes controllers.
  - LEVEL_IDENTITY+ <- RECONCILE DATA_PORTS ROUTE SPEC_SUB_IDENTITY:
    reconciliation needs a decidable sameness on the parts of a level-output, to
    know what to leave running. A part's identity is its value together with its
    route. Both are first-order data, so structural equality decides it and the
    author supplies no key. Equal values on different routes are distinct parts,
    and a list item carries its id in its route. Declined alternative:
    author-supplied keys, where a key clash silently collapses two parts into
    one. The TEA spec's open decision recommends the same answer for
    subscriptions, and leaves open whether equal values on different routes may
    share one underlying resource.
  - OWNED_RESOURCE+ <- LEVEL_IDENTITY SPEC_RESOURCE: a resource whose lifetime
    tracks a level-output (a GPU device behind a render pass, a socket behind a
    subscription) is owned by that level-output's reconciliation: created when
    the level-output first appears, released when it disappears. state holds a
    comparable description of the resource and never the resource itself.
  - MEMBERSHIP+ <- OWNED_RESOURCE LEVEL_IDENTITY CLOSURE: a member that an
    interleaved group creates at run time is a resource owned by a level-output
    of the group: the set of members that should be running, each a description
    plus a route. A member starts through init-fn when its description appears
    and stops when it disappears, and a restart re-derives the set. Work that
    runs once and reports back is no member: it is a tagged edge-output
    (REQ_RESP).
  - RESTART_SPLIT <- EDGE_LEVEL RECONCILE: edge versus level is a difference in
    meaning, not an optimization. An edge-output happens exactly once and a
    level-output is a current value, so after a restart the runtime re-derives
    and re-applies level-outputs and never replays edge-outputs. BEAM, though
    built on edges alone, already makes this split implicitly: a restarted
    process's init/1 re-creates its monitors, timers and registrations, and no
    message is resent. Kubernetes chose level-triggered reconciliation for the
    same reason.
- MAPPINGS <- IO COMPOSE: the three port kinds, readings, and the two
  compositions applied to each intended domain
  - DOMAIN_MODELING?+ <- EDGE_LEVEL READINGS LOCKSTEP INTERLEAVED: the modeling
    choices that the mappings below make, each tentative until a machine in its
    domain is built:
    - A fixed-timestep simulation tick is an edge-input, since each tick
      matters, in order. dt is a reading taken at each tick, and the render time
      one taken at each frame, so rendering between ticks is a step at each
      frame.
    - 3D programming maps as games do.
    - A CLI's argv is one occurrence of an edge-input. Its environment variables
      and tty size are readings.
    - A BEAM process's reads of ETS and persistent_term are readings, taken at
      the message that needs them.
    - A shader's frame is its one edge-input, and its uniforms are readings
      taken at each frame and kept in state.
    - Lockstep fits games, embedded systems and shaders. Interleaved fits UI and
      networking.
  - MAP_UI <- EDGE_LEVEL READINGS: edge-inputs: clicks, keys, HTTP replies.
    Readings: viewport size, current time. Edge-outputs: HTTP requests,
    navigation. Level-outputs: DOM, timer subscriptions.
  - MAP_GAME <- EDGE_LEVEL DOMAIN_MODELING: edge-inputs: key presses, packets,
    ticks, frames. Readings: gamepad axes, dt, the render time. Edge-outputs:
    one-shot sounds, network sends, saves. Level-outputs: draw list or scene
    graph and audio mix, interpolated at α (the fraction of the way between
    ticks, kept in state from the render time). 3D programming takes the same
    mapping.
  - MAP_SHADER <- EDGE_LEVEL SHAPE DOMAIN_MODELING: a shader is a machine
    stepped once per frame. A fragment shader is a pure view-fn over a state
    that holds its uniforms, and its varyings name the element of the view being
    computed; a compute-shader ping-pong is a step-fn at each frame.
  - SHADER_PARALLEL <- MAP_SHADER: a shader's one edge-input, the frame, orders
    frames and nothing within one, so no ordering constraint reaches its
    elements. The parallelism itself comes from a level-output computed
    independently per element.
  - MAP_EMBEDDED <- EDGE_LEVEL READINGS: edge-inputs: interrupts, UART receive.
    Readings: GPIO pins and ADC values, taken at the events that need them, as
    an oscilloscope samples at its trigger. Edge-outputs: UART transmit, flash
    writes. Level-outputs: pin levels, PWM duty cycle.
  - MAP_CLI <- EDGE_LEVEL DOMAIN_MODELING: edge-inputs: argv (one occurrence),
    stdin lines, signals. Readings: environment variables, tty size.
    Edge-outputs: stdout lines, file writes, exit code. Level-outputs: TUI
    screen, progress bar. Plain stdout is an edge-output; a TUI screen is a
    level-output.
  - MAP_BEAM <- EDGE_LEVEL MEMBERSHIP DOMAIN_MODELING: edge-inputs: messages,
    timeouts, DOWN notices. Readings: ETS and persistent_term, which BEAM reads
    inline inside callbacks, so a trace of messages cannot replay them; here
    each is an event, which a trace records. Edge-outputs: sends, and the spawn
    of a one-shot task. Level-outputs: timer and pubsub interest, and a
    supervisor's child specs.
- TEA_RELATION <- IO COMPOSE MAPPINGS: where this design and Elm's TEA meet
  - TEA_VOCAB <- SHAPE VIEW_IS_LEVEL_OUTPUT: TEA's terms, in this design's. The
    update function is step-fn, Model is state, Msg is edge-input, Cmd is
    edge-output, and view and subscriptions are level-outputs.
  - TEA_INPUTS?+: every value a TEA program reads arrives as a message, from a
    subscription or a task: window size and current time among them.
  - TEA_SUBSUMED <- SHAPE VIEW_IS_LEVEL_OUTPUT TEA_INPUTS READINGS: TEA is the
    one-machine special case of this design: a machine whose inputs are
    messages, as every machine's are here, and whose view and subscriptions are
    level-outputs.
  - TEA_TREE <- TEA_SUBSUMED WIRING SPEC_SERIAL: TEA's nested update, with its
    map and batch over commands and subscriptions, is composition inside one
    machine: the parent's step-fn calls the child's, and there is one queue. It
    is neither lockstep (the children do not advance together) nor interleaved
    (a child has no queue or address of its own). WIRING and ROUTE do by
    declaration what map does by hand.
  - PAUSE_PART! <- TEA_TREE: in the canvas, pausing should be confined to a part
    of its own, so that the part that feeds the shader is handed a time and
    knows nothing of pausing. Parts wired by hand inside one program, as
    TEA_TREE composes them, are close to what was expected.
  - ONE_CONCERN_PER_PART! <- PAUSE_PART: confining a concern that has state to
    one part, so that the others are handed a value derived from it, is advice
    to an author and no rule of the design. It is worth recording, and this
    claim is its record: it outlives any example that shows it. A guide for
    authors, when there is one, takes it from here.
  - ~~D4_IS_LEVEL_INPUT~~ <- SPEC_D4: replaced by READINGS, 2026-12-07, which
    answers the TEA spec's D4 with a sampled reading where this claim had a
    level-input.
  - ~~CLOCK_LEVEL_INPUT~~ <- D4_IS_LEVEL_INPUT: reversed by LEVEL_DROPPED on
    2026-12-07: the clock is read by a `Sampled` subscription. The owner's
    ruling of 2026-12-04 held the clock as a level-input preferable to a tick
    message, to a read command with a reply, and to keeping the clock outside
    `update`.
- CONTRACT+ <- IO COMPOSE RECONCILIATION CHECK_BY_REPLAY: the spec is a list of
  runtime and machine rules, and conformance is checked by replay -- ontology:
  replay-trace, conformance
  - RUNTIME_RULES+ <- CONTRACT: what a runtime promises each machine --
    ontology: nested-reply, in-flight, incarnation
    - SERIAL <- PURE_STEP: step-fn runs serially per machine, never concurrently
      with itself, since each call needs the state that the call before it
      returned
    - NESTED_REPLY <- SERIAL EDGE_LEVEL NAMED_PORTS SPEC_SERIAL SPEC_DRAIN: an
      edge-input that arrives while a step-fn call is running (a nested-reply,
      from a module that gives before it returns) is queued and delivered after
      the call returns, in arrival order, behind all that is queued. It is never
      a nested step-fn call, which would break SERIAL. Reconciliation likewise
      runs between step-fn calls and never during one; how often is each port's
      own matter (NAMED_PORTS). TEA's schedule, reconcile only once the queue is
      empty, is one lawful choice, and it can starve a level-output under a
      flood of edge-inputs; the Python's pump reconciles after each call. In the
      Python it is the account's PUMP ("a drain within a drain does nothing, so
      a result waits behind all queued"), tested by
      `pump_test::it_queues_a_result_behind_earlier_events`.
    - EDGE_OUTPUT_ORDER+ <- REQ_RESP NO_REPLAY: edge-outputs are performed in
      the order emitted, none twice, and after the level-outputs of the same
      call are reconciled, so that a result finds its subscription held. Nothing
      promises an edge-output a result (REQ_RESP). A runtime restart can leave
      an in-flight edge-output's fate unknown, and NO_REPLAY governs that case.
      In the Python it is the account's PERFORMED and PERFORMER; reconciling
      first is the choice of the Python's session (its plan's "Vetoable, not
      waiting", item 2).
    - FAIL_POLICY! <- SERIAL SPEC_D3: a runtime whose machine raises fails
      loudly, for good. The owner, to `python-rationalize` on 2026-12-07, of a
      pump whose function raises: "in python, we model 'total functions' as
      functions that raise AssertionError when out of supported bounds. ideally
      our types mean that we don't need such assertions, but if the pump handles
      assertionerror appropriately, it can treat the rest as 'total'. only
      non-assertionerror exceptions should count against totality. Pretty
      sure..." The Python's coordinator read it as: the pump fails loudly and
      takes nothing more at any exception, and does not drop the message and
      carry on; the spec states an `AssertionError` as an outcome the model has,
      and promises nothing after any other. The owner: "the first reading is
      right; you nailed it". What was decided from it is the Python's ledger's
      FAILURE and TOTAL_BY_ASSERTION, and the law is the account's FAIL: a
      failed run stands at a whole event. It is the fail-stop that the TEA
      spec's spikes recommend for the unexpected throw (SPEC_D3).
      - FAIL_REST+ <- FAIL_POLICY RESTART_SPLIT: what failing for good leaves to
        a supervisor, none of it built. The Python's failed pump does nothing
        more: it withdraws no level-output, keeps its queue untaken, and gives
        its machine nothing of the failure (its plan's "Vetoable, not waiting",
        item 8), and past failing for good a binding's behavior is its own (the
        account's U_FAILED). Whether to restart is the supervisor's separate
        decision, and a restart goes through init-fn (RESTART_SPLIT). Across a
        failure an edge-input is delivered at most once, the one place
        EDGE_LEVEL's exactly-once yields, as a BEAM process's mailbox dies with
        it. An effect that fails expectedly, such as a rejected request, is an
        edge-input that its performer gives.
    - LATE_REPLY+ <- EDGE_OUTPUT_ORDER FAIL_POLICY SPEC_LATE_REPLY: the runtime
      drops a result that has no live recipient: one that no subscription held
      at its turn gives, which covers a result that outlives its machine's
      interest in it, and any result to a machine that has failed. Every loop
      the TEA spikes built needed such drops, in both languages. In the Python
      the drop is the run's rule for every event, a result or not: the account's
      RUN, step 3, and FAIL. What keeps an earlier incarnation's result from a
      restarted machine that holds the same subscription waits on a restart
      being built (SLICE_COVERAGE): nothing pairs a result with its cause
      (REQ_RESP).
    - CANCEL_FATE? <- LATE_REPLY SPEC_CANCEL: two questions about an in-flight
      edge-output of a live machine. May the machine cancel it? The TEA spec's
      open decision recommends cancel functions, against a library that runs
      every command to completion. And how does the machine learn that a
      correlation-tag will never be answered: by its own timeout, which needs
      nothing new, or by a runtime guarantee that every tagged edge-output gets
      an outcome, which EDGE_OUTPUT_ORDER states and no interpreter that hangs
      can honor?
    - CONVERGE <- EDGE_LEVEL SHAPE RECONCILE LEVEL_IDENTITY READINGS:
      level-outputs converge to view-fn applied to the current state, and
      intermediate values may be skipped. A level-output changes only with
      state, so one that moves with time, as time-interpolated rendering does,
      holds the time in state, a reading taken at each frame. Convergence is
      judged by LEVEL_IDENTITY.
    - NO_REPLAY <- RESTART_SPLIT: on restart, the runtime re-applies
      level-outputs and never replays edge-outputs
    - RULE_HOMES?+ <- CLOSURE PUMP TEA_PROGRAM: each rule is kept by the pump,
      or by a machine that wraps the machines it serves. The pump keeps SERIAL,
      NESTED_REPLY, FAIL_POLICY and the at-most-once of EDGE_OUTPUT_ORDER. A
      wrapping machine keeps its rules inside its own step-fn, where
      MACHINE_CONF checks them by exact replay and a proof can cover every
      machine it wraps:
      - The loop of `spec/README.md` wraps one program. It keeps
        correlation-tags, the order of EDGE_OUTPUT_ORDER and LATE_REPLY's drop
        of a reply nobody is owed, each proved for every program (TEA_PROGRAM).
      - An interleaved group, which to its members is part of the runtime, keeps
        routing, mailbox order and LATE_REPLY.

      Strongest disconfirmer: a spike in which incarnations cannot be told apart
      from group state.
  - CONFORMANCE+ <- CONTRACT: how an implementation is checked against the rules
    -- ontology: reference-machine, trace-suite
    - MONITORS! <- CHECK_BY_REPLAY: a trace is what a monitor wrote, and a
      monitor is placed where one is wanted: "explicit Monitors inserted just
      where we want", "to avoid ad-hoc special casas about where/how to tqake
      traces but isntead allow it to be explicitly denoted/configured", and as
      "a generic tool for driving, producing data for visualizations/debugging."
      A monitor writes no state: "perhaps monitors should never write out
      state", and to "monitors never write state", with its consequences,
      "agreed." The owner, to `python-rationalize` on 2026-12-06, the second
      relayed by the session `lean-vs-python`. What was decided from it is the
      Python's ledger's claim of the same label.
    - REPLAY_TRACE <- MONITORS DATA_PORTS CHECK_BY_REPLAY: a replay-trace is the
      records of one monitor on a machine, as language-neutral JSON lines: what
      the machine was given and what it gave at each call, and never its state.
      The traces under `spec/` are of a monitor of a program's run, one record
      for each event the run takes, with the output of each call at it.
      DATA_PORTS makes every one of these values serializable. Stated as the
      account's MONITOR, WIRE and TRACE.
    - TRACE_EQUIV <- REPLAY_TRACE KERNEL_EQUIV MC_TOOLS: equivalence of machines
      is the kernel's relation, read on ports: two machines are equivalent if
      they produce the same edge-outputs and level-outputs on every input
      sequence. A trace-suite samples that relation. For a machine built from
      the sibling kernel's combinators it can be proved; for any other it can be
      property-tested over generated input sequences (Hypothesis, Plausible).
    - MACHINE_CONF <- CHECK_BY_REPLAY REPLAY_TRACE PURE_STEP: a machine conforms
      if replaying a replay-trace reproduces its edge-outputs and level-outputs
      exactly
    - RUNTIME_CONF+ <- REPLAY_TRACE: a runtime conforms if, running a
      trace-suite of reference-machines, it produces replay-traces that satisfy
      SERIAL, NESTED_REPLY, EDGE_OUTPUT_ORDER, FAIL_POLICY, LATE_REPLY, CONVERGE
      and NO_REPLAY
    - FLOAT_REPLAY <- MACHINE_CONF: floating point that differs across platforms
      breaks bit-exact replay, and exact comparison admits no tolerance. So
      conformance requires bit-exact arithmetic (fixed point, or the same
      binary), or hashes taken over quantized values.
    - WHOLE_NUMBERS! <- FLOAT_REPLAY: whole numbers only is fine for the formal
      side, meaning replay-traces and conformance.
    - PROGRAM_FRACTIONS? <- WHOLE_NUMBERS: may an end-user's program carry a
      fraction? The owner left it undetermined; their ruling closes it.
    - TRACE_SIZE <- REPLAY_TRACE READINGS: a replay-trace records the
      edge-inputs a machine is given, and a reading reaches a machine only as
      one, so a source with more readings than a machine could take costs a
      trace only the readings the machine's subscriptions hand it: one per
      key-down, for the time at each key-down. Replay needs no accessor that
      watches what a function reads.
  - PORTING <- CONTRACT: what a conforming runtime needs from a host language
    - C_BINDING+: in C, state is a struct and step-fn takes a pointer to it.
      Edge-outputs go into a fixed buffer the caller supplies, and edge-inputs
      and edge-outputs are tagged unions. The tagged unions are the type-safety
      loss PORTABLE allows.
    - CHECKED_MEMBERS! <- PORTABLE: names as strings are good enough for the
      spec. An end-user wants members a type checker can check: a binding gives
      a program's author a checked type per kind of message, and the name as a
      string exists only on the wire. In the Python the checked type is the
      event's own class, written on the wire under the class's bare name
      (DATA_PORTS). (The level-input as a raw dict, which this ruling also
      allowed, went with LEVEL_DROPPED.)
    - LINEAR: a step-fn that mutates state in place is still a function from old
      state to new, provided nothing keeps a reference to the old one
    - BOUNDED_OUTPUT <- C_BINDING: a cap on edge-outputs per step-fn call means
      no heap allocation and analyzable worst-case execution time, which
      embedded systems need
    - SNAPSHOT_OPT+ <- LINEAR: large state forces in-place updates, which
      conflicts with rollback and time-travel debugging, so the spec names
      snapshotting as an optional capability
- KERNEL_RELATION+ <- COMPOSE CONFORMANCE TEA_RELATION: how this design meets
  the sibling Lean kernel, which proves facts about lockstep machines --
  ontology: kernel-term
  - KERNEL_AS_LOCKSTEP <- LOCKSTEP KERNEL_CORE KERNEL_SYNC KERNEL_LAWS_GENERIC:
    a lockstep group over finite types is a kernel-term: its wiring is `seq` and
    `par`, its state a `loopD` register, its step-fn an `arr`, and the group
    normalizes to one register around one pure function. For those groups the
    kernel is the proved core. A group with unbounded state is the same wiring
    on the record's `seq`, `par` and `loopD`: it has the laws and the
    congruences, and lacks the normal form and the equivalence checker
    (FINITE_GAP). Nothing in the kernel is the interleaved layer's: `seq` and
    `par` advance both parts within one tick.
  - CYCLE_UNWRITABLE <- CYCLE_CHECK KERNEL_FEEDBACK: the kernel is the instance
    of CYCLE_CHECK's single feedback form: its only feedback constructor
    includes the register, so a cycle without delay cannot be written. A
    lockstep wiring language built the same way makes LOCKSTEP's "any cycle is
    delayed one tick" hold by construction.
  - EDGE_AS_OPTION <- LOCKSTEP EDGE_LEVEL KERNEL_TYPES KERNEL_ABSENT: in
    lockstep every port has a value on every tick, so an edge port, every input
    among them, is a sum type, absent or present on each tick, and a
    level-output is a plain value. Machines are then terms over sums and
    products, with no new kernel constructor. The kernel's background already
    builds zero-or-many outputs this way. One occurrence per tick is what a sum
    carries; several need a list type, which the finite kernel lacks
    (FINITE_GAP). Sampling adds no port: a subscription that samples is itself a
    mealy machine (`python/tea/sampling.py`).
  - FINITE_GAP? <- KERNEL_LAWS_GENERIC KERNEL_DECEQ: how does a machine with
    unbounded state (pending requests, strings, maps) get what the kernel gives
    a finite one? The record carries any state type, and trace equivalence, the
    laws, the congruences and causality are proved on it. Finiteness is what the
    equivalence checker, the normal form and the checked passes need. An answer
    would state which part of an unbounded machine those can reach, and which
    proofs survive the split. A candidate answer is an extended finite state
    machine (EFSM): the kernel holds a finite control skeleton, and the
    unbounded data lives outside it, reached through guards (kernel inputs that
    report predicates on the data) and actions (kernel outputs that name data
    updates). Proofs then cover the control skeleton for every data value the
    guards abstract.
  - SOUND_PASSES <- KERNEL_AS_LOCKSTEP KERNEL_PASS KERNEL_DECEQ: an optimizer
    pass over lockstep machines carries a proof that it preserves TRACE_EQUIV,
    because it is a kernel pass. This is stronger than the sampled conformance
    of TRACE_EQUIV, and available to the kernel-term fragment only. An external
    optimizer joins by having its result confirmed by the kernel's equivalence
    checker (proved correct), which is feasible only for machines of small
    state.
  - SUBSTITUTION <- KERNEL_CONGRUENCE TRACE_EQUIV: replacing a machine by a
    TRACE_EQUIV one, anywhere inside a lockstep composition, preserves the
    composition's TRACE_EQUIV. This holds for machines over any types, since the
    congruences are proved on the record. A machine is then checked once and
    holds in every lockstep context. Nothing here shows the same for interleaved
    composition (INTERLEAVED_AS_SCHEDULED).
  - INTERLEAVED_AS_SCHEDULED? <- KERNEL_SYNC EDGE_AS_OPTION CLOSURE SCHEDULE:
    can an interleaved group over finite types be written as a kernel-term?
    CLOSURE and SCHEDULE make it a machine over host types. The kernel sketch:
    members sit in a lockstep `par`, each edge port is a sum (EDGE_AS_OPTION),
    and the schedule input chooses which member sees its edge-input on a tick
    and which sees an absence. An answer would be a two-member group written
    this way, with the commutation law of two independent members proved. That
    law is coarser than TRACE_EQUIV: swapping two adjacent schedule entries of
    independent members changes the input sequence, so it equates runs up to
    that swap.
  - CAUSAL_PREFIX <- REPLAY_TRACE KERNEL_CAUSAL: the kernel proves that one
    output is produced per input and that the first k outputs depend only on the
    first k inputs. For a replay-trace this means one record per step-fn call,
    and that a recorded prefix fixes the outputs of that prefix, so a trace can
    be checked incrementally and a divergence located at its first differing
    record.
  - TIMING_RELATIONS? <- KERNEL_TIMING TEA_PROGRAM: which relation equates two
    machines that differ only in skipped level values? TRACE_EQUIV equates
    traces tick by tick. CONVERGE lets a runtime skip intermediate level-output
    values, and a registered output arrives a tick late, so neither is a
    TRACE_EQUIV. The late arrival has its relation, the kernel's `Delayed k`: a
    congruence for `seq` and `par` in the cases KERNEL_TIMING lists and, by a
    proved counterexample, none for `loopD`. The skipping has no relation yet.
    An answer would define one (equality after dropping skipped or repeated
    level values) and show where it is a congruence. One piece exists for the
    loop of a TEA program: removing a tick with no arrival changes no other
    record.
  - LIVENESS? <- KERNEL_EQUIV SCHEDULE: which layer states that something
    eventually happens (every tagged edge-output is answered, a mailbox drains)?
    The record's semantics is over finite input lists, so every theorem on it is
    a safety property, and EDGE_OUTPUT_ORDER's promise of an outcome is a
    liveness one. An answer would be a predicate over the infinite runs of a
    record, with a fairness assumption on the schedule, and one such property
    proved for a two-member group.
  - KERNEL_ORACLE <- KERNEL_EXEC TRACE_EQUIV PYTHON_REFERENCE: the reference for
    replay-traces is the Python, and the kernel's executable semantics replays
    them. The seven traces under `spec/*/traces/` are written by
    `python/traces.py`, each of a monitor of a program's run. The kernel's
    `TeaTrace` replays all seven at each `lake test` (117 of 117 records agree),
    and 1200 more drawn from the Python when asked (66222 records); the
    TypeScript's core and record replay the seven. Nothing of the replay is
    proved in Lean: the account's TRACE_IS_RUN is owed there (its LEAN_OWES). --
    certified(`lake test` from `docs/dev/mealy-kernel/`, of the Python at
    `3cab9bb`, and `pnpm test` in `typescript/`: run by their sessions and
    reviewed by the coordinator on 2026-12-08, the bridge plan's units 023 and
    024; not rerun by the pass that wrote this)
  - FINITE_CODEGEN? <- EDGE_AS_OPTION KERNEL_CORE KERNEL_LAZY C_BINDING: can a
    kernel-term compile mechanically to C_BINDING's shape? The normal form is
    one register around one pure function over finite types, so state is an
    enumeration, step-fn a case analysis, and edge-outputs are bounded by
    construction (BOUNDED_OUTPUT holds for free). An answer would be a generated
    C machine that passes the same trace-suite as a hand-written Python one, and
    reports its size, because normalizing multiplies state spaces.
  - RULES_AS_TRACE_PREDICATES? <- RUNTIME_RULES REPLAY_TRACE KERNEL_EXEC: can
    the runtime rules (SERIAL, NESTED_REPLY, EDGE_OUTPUT_ORDER, NO_REPLAY) be
    stated as predicates over replay-traces, in Lean or in a small checker, so
    that the spec's runtime half has a formal checker as well? The rules concern
    a runtime's behavior around machines, which the kernel does not model; a
    trace is a plain list of records, so the predicates are definable. An answer
    would be SERIAL and EDGE_OUTPUT_ORDER written as predicates and one runtime
    trace checked against them.
  - TEA_BASIS <- TEA_SUBSUMED TEA_ALT_PROOF KERNEL_TYPES KERNEL_FN_DATA
    FINITE_GAP BASIS_SEMANTIC_LAYER: the formal basis of a design satisfying
    TEA_ALT. A TEA program's model holds unbounded data (strings, lists,
    records) and its update is a function the author writes in the host
    language. The kernel's types are finite and its pure functions are data. The
    design stands on BASIS_SEMANTIC_LAYER; the other candidates below were
    declined for the reasons each gives.
    - BASIS_KERNEL_DIRECT <- KERNEL_TYPES KERNEL_FN_DATA: kernel-terms cannot be
      the basis for TEA programs. The kernel cannot hold a model with a string
      or a list, and an author cannot write `update` as host code, so terms
      serve only the finite fragment.
    - ~~BASIS_KERNEL_GENERAL~~ <- KERNEL_TYPES KERNEL_FN_DATA KERNEL_CONGRUENCE
      KERNEL_DECEQ KERNEL_LAWS_GENERIC: rejected for BASIS_SEMANTIC_LAYER. It
      would generalize the kernel by replacing its closed type universe and its
      `Fn` data with a parameter, the host's types and functions, and keep the
      four combinators and the trace theory. Congruence, bisimulation and the
      normal form plausibly carry over, since the normal form needs no table
      once functions are opaque. `decEq`, `Fn.ofFun`, the cost model and
      enumeration do not. It gives up the reasons for D-004 and D-005. Evidence
      it is cheap: `Mealy/Semantics.lean`, `Mealy/Laws.lean` and the congruence
      proofs never enumerate a type (KERNEL_LAWS_GENERIC), so they should port
      unchanged. Not tried.
    - BASIS_SEMANTIC_LAYER! <- KERNEL_LAWS_GENERIC KERNEL_EQUIV KERNEL_NONDET
      TEA_SUBSUMED: chosen; proposed by the kernel's agent, and accepted by the
      owner in the kernel session on 2026-12-04: "Accepted". A plain record (a
      state type, an initial state and a step function over arbitrary types)
      sits beneath the kernel's syntax. Trace equivalence, bisimulation,
      congruence and the laws are stated once, on the record, and the kernel's
      term-level theorems become corollaries through a denotation. TEA_ALT
      stands on the record, whose types are the host's; ports, interleaving and
      the runtime rules are sibling libraries over it. It beats
      BASIS_THIN_BRIDGED by having one definition of equivalence and no bridge
      proof to owe, and BASIS_KERNEL_GENERAL by leaving the kernel's syntax,
      D-004 and D-005 untouched. Built: `mealy-kernel/Mealy/`'s `Machine.lean`
      and `MachineLaws.lean` (KERNEL_EQUIV, KERNEL_CONGRUENCE).
    - ~~BASIS_THIN_BRIDGED~~ <- KERNEL_EQUIV KERNEL_NONDET DATA_PORTS
      TEA_SUBSUMED: rejected for BASIS_SEMANTIC_LAYER. TEA_ALT stands on a
      separate, thin basis: a machine is init-fn, step-fn and view-fn over host
      types, with edge and level ports, effects as data (DATA_PORTS), the
      runtime rules, and trace equivalence defined as the kernel defines it, by
      agreement on every input sequence. A bridge takes a machine whose types
      are finite to a kernel-term, so SOUND_PASSES and SUBSTITUTION cover that
      fragment. The kernel's own precedent is nondeterminism, which stays out as
      a sibling library with its own term type and a function into the core
      (KERNEL_NONDET). TEA_ALT's validity is an embedding of TEA programs, a
      statement over unbounded types, which this basis can state and the kernel
      as it stands cannot. The kernel's proofs stay intact. Building the bridge
      would test it.
  - BASIS_FIT?+ <- PURE_STEP EDGE_LEVEL NO_REPLAY SCHEDULE TLA_MAP
    BASIS_SEMANTIC_LAYER: the Mealy record is the basis because it is the
    smallest core that executes, and the neighboring formalisms are layers over
    it. Expressive power does not choose among them, since each encodes the
    others once a datapath is added. Declined alternatives, each with what
    making it executable and replayable turns it into:
    - A Moore machine (output a function of state alone) emits within the tick
      when its output is read after the transition, with its edge-outputs held
      in state. An edge-output then persists as a level does: the runtime must
      read it exactly once, and a restart that re-derives outputs from state
      re-emits it, against NO_REPLAY. The Mealy step attaches an edge-output to
      a transition and a view-fn to a state, so the edge/level split is in the
      types.
    - An I/O automaton whose every choice is supplied and recorded is a Mealy
      machine with the choices as an edge-input, which is SCHEDULE.
    - A TLA+ specification made executable is an Init and a deterministic Next,
      which are init-fn and step-fn (TLA_MAP). Its implementations are then
      checked by recorded trace, as this design's are.

    Strongest disconfirmer: a property the owner needs that no relation on Mealy
    records states. The nearest candidates are the commutation law of
    INTERLEAVED_AS_SCHEDULED, and LIVENESS.
- PROOFS <- MVC_GEN CONTRACT KERNEL_RELATION: one proof of existence per
  attribute of MVC_GEN, and the plan that supplies them
  - ASSURANCE_GRADES+ <- SOUND_PASSES SUBSTITUTION TRACE_EQUIV MACHINE_CONF
    MC_TOOLS TEA_PROGRAM: FORMAL's "highly amenable" is met in three grades,
    each cheaper and promising less. A claim about this design says which grade
    it holds at.
    - Proved: for any machine, the laws and SUBSTITUTION; for the loop of any
      TEA program, its invariants (TEA_PROGRAM); for kernel-term machines,
      decided equivalence and SOUND_PASSES as well.
    - Checked: any machine, by exhaustive or property-based exploration against
      a model (MC_TOOLS, TLA+).
    - Sampled: any machine or runtime, by trace-suite conformance
      (MACHINE_CONF).

    This answers FORMAL for the whole design without claiming proofs the kernel
    cannot give (FINITE_GAP, INTERLEAVED_AS_SCHEDULED, TIMING_RELATIONS,
    LIVENESS).

  - SPECCED_PROOF+ <- MACHINE_CONF RUNTIME_CONF KERNEL_ORACLE: SPECCED counts as
    met when a machine passes MACHINE_CONF and a runtime passes RUNTIME_CONF, in
    the same shape as the CommonMark spec tests
  - PORTABLE_PROOF+ <- C_BINDING SPECCED_PROOF: one replay-trace suite passing
    on both a Python and a C runtime demonstrates PORTABLE. The two sit at
    opposite ends (dynamic and garbage-collected; static with no allocation).
    - PORTABLE_FROM_TEA_ALT?+ <- PORTABLE_VIA_TEA TEA_ALT_PROOF PORTABLE_PROOF
      KERNEL_NO_EXPORT: solving TEA_ALT supplies PORTABLE's design but not its
      proof. A TEA_ALT design that fixes data-only ports and a language-neutral
      replay-trace spec reduces PORTABLE to writing one runtime and translating
      machines per language. It supplies neither the runtimes nor the
      translations. Lowering kernel-terms to transistors is a different target:
      it covers finite machines only, and no netlist exporter exists
      (KERNEL_NO_EXPORT), so it is not evidence for PORTABLE in Python, TS and
      C. V0_BUILT is the evidence so far: two bindings were written from the
      spec, and each needed its own runtime.
    - TS_EVIDENCE?+ <- PORTABLE_PROOF: a TypeScript runtime adds no evidence for
      PORTABLE beyond what Python and C give, since TypeScript sits between
      them. A C binding would close it, by comparing what each of the three
      bindings forced the spec to change.
  - TEA_ALT_PROOF+ <- TEA_SUBSUMED DATA_PORTS V0_PLAN TRACE_SIZE: TEA_ALT is
    demonstrated by reimplementing Elm's counter-plus-HTTP example and matching
    Elm's version in size and in replay fidelity. TEA_SUBSUMED alone does not
    demonstrate it, because this design pays a cost TEA does not: the view names
    its edge-inputs as data (DATA_PORTS), where Elm's Html holds functions. The
    size comparison counts it. Replay is as plain as TEA's, since every input is
    a message in both (TRACE_SIZE).
    - TEA_ALT_SIZED <- TEA_ALT_PROOF: shown in the Python on 2026-12-07
      (`8eab863`). In lines of code, by that unit's count and not recounted: the
      counter is 31 to Elm's 24, and the HTTP example 43 to Elm's 45, with
      DATA_PORTS's cost counted (four lines for `Button`). The pair is
      `tea.MachinePair(counter.Counter(), book.Book())`, where Elm's needs a
      parent with `Cmd.map` and `Html.map`, and its trace replays with no
      divergence. VIEW_INPUTS_UNPLACED bounds it. The TypeScript's is owed with
      its port.
  - FORMAL_PROOF?+ <- TLA_MAP IOA SCADE P_LANG MC_TOOLS ASSURANCE_GRADES
    V0_PLAN: the pattern is amenable to formal methods: IOA covers interleaved
    composition, SCADE lockstep composition, P_LANG production use, and MC_TOOLS
    checking of real code. The sibling kernel is a proved instance for the
    lockstep fragment. V0_PLAN's checked machine carries the demonstration to
    this design. It closes when the literature facts are checked against sources
    and that machine is built.
  - V0_PLAN+ (todo) <- V0_EXISTENCE PUMP CLOSURE: the minimal version zero has
    four parts, one per attribute:
    - a one-page spec plus the replay-trace schema (SPECCED)
    - a pump in Python and a no-malloc pump in C, each running one interleaved
      group and one lockstep group against the same replay-trace suite
      (PORTABLE)
    - one small machine, such as a debounced button with a timeout, run on both
      runtimes and checked with Hypothesis or TLA+ (FORMAL)
    - a reimplementation of Elm's counter-plus-HTTP example (TEA_ALT)
  - V0_BUILT <- V0_PLAN ACCEPTANCE KERNEL_ORACLE: what stands of V0_PLAN's four
    parts, on 2026-12-08. The build followed ACCEPTANCE, by the plan in
    `../subagent-handoffs.kb/kernel-to-tea-bridge.md`, so it has TypeScript
    where V0_PLAN has C, and a pausable canvas beside V0_PLAN's Elm counter.
    - For SPECCED: built. `spec/README.md`, and seven traces of four examples,
      written by the Python.
    - For PORTABLE: a Python binding with its pump and host; and a TypeScript
      core and record, and the kernel's `TeaTrace`, each of which replays the
      seven traces. Unbuilt: the TypeScript's pump, host and page (the bridge
      plan's unit 024, stages 2 and 3); a C pump; and a group of either kind
      whose members are wired to each other (ROW_IS_LOCKSTEP).
    - For FORMAL: the laws that the account marks proved hold in the kernel's
      `Tea/` for every program (TEA_PROGRAM). Unbuilt: a machine checked with
      Hypothesis or TLA+.
    - For TEA_ALT: three programs: the canvas, an asker whose cause has a
      result, and Elm's counter and HTTP example side by side, sized against
      Elm's (TEA_ALT_SIZED).

    -- certified(`find spec -name '*.jsonl'`; KERNEL_ORACLE's checks;
    2026-12-08)

  - GAPS_LATER! <- GOAL_ORDER V0_BUILT: what stands between the built slice and
    a generalized MVC is recorded as open claims, for later milestones, and is
    not worked now. They are V0_PLAN's unbuilt groups and C pump,
    INTERLEAVED_AS_SCHEDULED, FINITE_GAP, TIMING_RELATIONS, LIVENESS,
    RULES_AS_TRACE_PREDICATES, TS_EVIDENCE, DOMAIN_MODELING, CANCEL_FATE,
    EDGE_LEVEL_FIT, OVERFIT and SLICE_COVERAGE.
  - OVERFIT? <- ACCEPTANCE V0_BUILT: is the design fitted to its own examples?
    The spec, both programs and the traces were written together. A program that
    existed first, in a domain other than UI, written as a machine with no
    change to the spec, would answer.
  - SLICE_COVERAGE? <- V0_BUILT: does the built slice stand for the rest? The
    spec declares stop, restart, failure and cancellation absent, so
    RESTART_SPLIT, NO_REPLAY, FAIL_POLICY, OWNED_RESOURCE and MEMBERSHIP have no
    machine behind them. A runtime that builds them, replaying traces that
    exercise each, would answer.
- LITERATURE: published work this design leans on, proper nouns last --
  ontology: ioa, scade, p-lang, mc-tools, rollback, sans-io, efsm
  - IOA?+: I/O automata (Lynch & Tuttle, 1987) give a compositional theory for
    interleaved machines
  - SCADE?+: SCADE, built on Lustre, has a code generator qualified under
    DO-178C for avionics
  - P_LANG?+: the P language is used for production protocols and drivers at
    Microsoft and AWS
  - MC_TOOLS?+: Erlang QuickCheck's eqc_statem, Hypothesis's
    RuleBasedStateMachine and Rust's stateright all model-check or property-test
    code shaped like a state machine
  - ROLLBACK?+: lockstep and rollback netcode (GGPO) work only with a
    deterministic step over recorded inputs
  - SANS_IO?+: sans-IO libraries such as Python's h11 show that protocol logic
    with effects as data is practical in a dynamic language
  - EFSM?+: extended finite state machines pair a finite control with data
    variables, and gate transitions on guards over the data and perform actions
    that update it
- SIBLING_WORK: what two other efforts in this repository established, read from
  their prose on 2026-12-02 (paths relative to `docs/dev/`) -- ontology:
  tea-spec, mealy-kernel
  - KERNEL_IMPORT: every `KERNEL_` label cited in this ledger, and TEA_PROGRAM,
    is defined in `mealy-kernel/claims.md`, which the kernel's own agent keeps
    current. This ledger restates none of them; read the claim there before
    relying on it.
  - SPEC_SERIAL: `SPEC.md` F8: messages are processed one at a time, in dispatch
    order, with no re-entrancy; subscriptions are reconciled, and `render` is
    called, only once the queue is empty
  - SPEC_DRAIN: `claims.kb/decisions.kb/dispatch-synchrony.md` (open): in every
    loop the spikes built, a dispatch made inside a running drain only enqueues,
    and ordering then needs no microtask. A synchronous drain runs `update`
    inside the replying adapter's stack, where its bugs can be swallowed
    (measured in both languages). The microtask alternative was never built.
  - SPEC_FUNCTIONS: `claims.kb/findings.kb/elm-style-mapper-equality.md` and
    `claims.kb/decisions.kb/reply-routing.md` (open): a command that holds a
    function compares equal in tests only when `map` stores the function as a
    node and every mapper is a named module-level function, which no type
    enforces, and it is not plain data to clone, post or log. Splitting `update`
    from the interpreters across a worker boundary works under either design.
    The recommended route (agent-signed) is a message constructor that the
    runtime stores as data.
  - SPEC_D4: `SPEC.md` D4 asks whether a synchronous read is a command with a
    reply or something lighter; `claims.kb/decisions.kb/sync-reads.md`, open,
    recommends the read command, with thin evidence
  - SPEC_D3: `SPEC.md` D3 asks what happens when a handler throws;
    `claims.kb/decisions.kb/failure-policy.md`, open, recommends fail-stop,
    built in both Python and TypeScript
  - SPEC_SUB_IDENTITY: `claims.kb/decisions.kb/subscription-identity.md` (the
    spec's D2, open) has three candidates. Keyed: a key clash silently collapses
    two subscriptions. Request-shared: equal requests on different routes share
    one source; never built. Request and route: identity is the request plus the
    route, with no keys, and it needs the route to be data. The last is
    recommended (agent-signed) and is what both integrated cores run.
  - SPEC_CANCEL: `claims.kb/decisions.kb/command-cancellation.md` (open):
    whether a handler may return a cancel function. Recommended yes
    (agent-signed), against effect-tea, where a started command runs to its end
    and its reply always arrives. A command that never replies keeps its entry
    until `stop`.
  - SPEC_LATE_REPLY: `claims.kb/findings.kb/late-reply-guards.md`: every loop
    the spikes built, in both languages, had to drop four kinds of reply that
    the spec's F9 does not name: a second reply to one command, a reply from a
    stopped source, any reply after `stop`, and a reply to a cancelled command
  - SPEC_RESOURCE: `claims.kb/decisions.kb/resource-home.md` (open): the spec
    has no term for a resource. Of four candidates, a subscription that owns the
    resource is recommended (agent-signed): it is the only one coded that leaks
    nothing on `stop`, and its one cost is that a user of the resource reaches
    it by name only.
