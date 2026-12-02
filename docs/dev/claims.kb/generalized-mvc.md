# Claim ledger: generalizing MVC

2026-12-02. Notation: `Skill(llm-claims)`. The literature facts (IOA, SCADE,
P_LANG, MC_TOOLS, ROLLBACK, SANS_IO, EFSM) have not been checked against
sources. The facts about the sibling efforts (SIBLING_WORK) were read from their
prose in `docs/dev/` and, for the Lean kernel, from the definitions in
`mealy-machine-discussion/Mealy/`. Nothing in them was run.

- MVC_GEN!: a generalization of MVC that can apply to any subsystem
  - DOMAINS!: intended applications: games, 3D programming, shaders (listed
    tentatively), UI, embedded systems, CLI, and networking (think: Erlang's
    BEAM)
  - SHADERS+ <- MAP_SHADER V0_EXISTENCE: shaders are in scope, as the level-only
    case. Including them costs nothing at version zero, because V0_EXISTENCE
    asks for proof per attribute, not per domain.
  - V0_EXISTENCE!: at version zero, the attributes below need only proof of
    existence, not actual existence
  - FORMAL!: highly amenable to formal methods, and to informal reasoning
  - TEA_ALT!: a valid alternative to Elm's TEA
  - PORTABLE!: implementable in many languages, including Python, TS and C,
    possibly with some loss of compile-time type safety
    - SPECCED!: has a spec that implementations can easily be checked against
  - TEA_FIRST! <- TEA_ALT: work on TEA_ALT first, on the user's conjecture that
    solving it largely yields PORTABLE too: "if so, let's focus on TEA_ALT".
    PORTABLE_FROM_TEA_ALT assesses the conjecture.
- MACHINE+ <- MVC_GEN: a subsystem is a Mealy machine (output depends on state
  and input) whose effects are data, interpreted by a separate runtime. Declined
  alternative: frameworks whose callbacks perform I/O directly. -- ontology:
  component, runtime, component-state, init-fn, step-fn
  - PURE_STEP+: step-fn is total (defined for every input) and deterministic. It
    never reads a clock, entropy or I/O. Time arrives as input; randomness is a
    seed kept in component-state or entropy supplied as input.
  - PRIOR_ART+: TEA, gen_server, sans-IO protocol libraries, Lustre and
    fixed-timestep game loops all share the Mealy shape. Only TEA, sans-IO and
    Lustre also keep effects as data: gen_server callbacks and typical game
    loops perform I/O inline.
  - TLA_MAP: init-fn and step-fn correspond directly to TLA+'s Init and Next
- IO+ <- MACHINE: every input and output port is either edge or level --
  ontology: edge, level, edge-input, level-input, edge-output, level-output,
  port, project-fn, correlation-tag
  - SHAPE+ <- NAMED_PORTS: the three functions' signatures:
    - init-fn : () → (component-state, [edge-output])
    - step-fn : (component-state, edge-input, level-input) → (component-state,
      [edge-output])
    - project-fn : (component-state, level-input) → level-output, one project-fn
      per level-output port
  - EDGE_LEVEL+: an edge port carries occurrences that each matter, exactly once
    and in order. A level port carries a current value, where intermediate
    values may be skipped. Every input is an edge-input or a level-input; every
    output is an edge-output or a level-output.
  - SOURCE_PORTS+: edge or level is a property of a port, not of a physical
    source. One keyboard can feed an edge-input port (key-downs) and a
    level-input port (which keys are held).
  - MVC_SPLIT+: classical MVC's controller splits in two. Decoding raw input
    into domain edge-inputs becomes an adapter, either in the runtime or as an
    upstream component. Applying those edge-inputs becomes step-fn.
  - VIEW_IS_LEVEL_OUTPUT+: TEA's view and subscriptions are both level-outputs.
    Subscriptions are a view whose audience is the runtime.
  - NAMED_PORTS+: each level-output port has its own project-fn, so the runtime
    can compute each at its own rate (audio at 48 kHz, video at 60 Hz).
  - REQ_RESP+: request/response is an edge-output carrying a correlation-tag,
    with the result arriving later as an edge-input. gen_server's call and TEA's
    Cmd Msg tagger are sugar over this.
  - DATA_PORTS+ <- EDGE_LEVEL SPEC_FUNCTIONS KERNEL_FN_DATA: every value on a
    port is first-order data, holding no function and no handle to one.
    Equality, hashing, serialization and transfer across a process or language
    boundary are then defined for it. Declined alternative: TEA-style commands
    that hold a reply-building function, which a spike found cannot be compared
    by equality or cloned across a boundary. Cost: a reply needs a declared
    route back to its sender (ROUTE).
  - LEVEL_INPUT_ENCODING+ <- EDGE_LEVEL SPEC_D4: a value the component reads can
    reach it two ways. As a level-input it is sampled atomically with the
    step-fn call. As an edge-input it answers an edge-output request. Use a
    level-input for values read every step, or at a high rate, that are not
    worth queueing (dt, gamepad axes). Use the edge round trip where each answer
    must be recorded anyway, or where the read can fail (clock, random number,
    file). Both are lawful, and a design that forces every read through one
    encoding pays for it in the other's cases.
- RECONCILIATION+ <- IO: how the runtime keeps a level-output current, and what
  that makes of restarts and resources -- ontology: reconcile, level-identity,
  owned-resource
  - RECONCILE+: the runtime realizes each level-output by reconciliation:
    compare the latest level-output with what is currently in place, then apply
    the difference. Instances: VDOM diffing, immediate-mode redraw (the trivial
    reconciler), GPIO register writes, Kubernetes controllers.
  - LEVEL_IDENTITY+ <- RECONCILE DATA_PORTS SPEC_SUB_IDENTITY: reconciliation
    needs a decidable sameness on level-output values, to know what to leave
    alone. Where values are first-order data, structural equality serves. Where
    a value stands for something with its own lifetime (a subscription, a GPU
    pipeline, a DOM node), its port declares an explicit key and the runtime
    matches by key. A spike found structural identity sound only for some
    values, and whether two routes may share one identity is open.
  - OWNED_RESOURCE+ <- LEVEL_IDENTITY SPEC_RESOURCE: a resource whose lifetime
    tracks a level-output (a GPU device behind a render pass, a socket behind a
    subscription) is owned by that level-output's reconciliation: created when
    the level-output first appears, released when it disappears. component-state
    holds a comparable description of the resource and never the resource
    itself.
  - RESTART_SPLIT+ <- EDGE_LEVEL RECONCILE: edge versus level is a difference in
    meaning, not an optimization. After a restart, the runtime re-derives and
    re-applies level-outputs and never replays edge-outputs. BEAM, though built
    on edges alone, already makes this split implicitly: a restarted process's
    init/1 re-creates its monitors, timers and registrations, and no message is
    resent. Kubernetes chose level-triggered reconciliation for the same reason.
- COMPOSE+ <- IO: components compose through two operators that nest --
  ontology: lockstep, interleaved, island, route
  - INTERLEAVED+: interleaved actors. Edge-outputs are wired to other
    components' edge-inputs by address, and supervision is the runtime's policy
    when step-fn fails. This fits UI and networking.
  - LOCKSTEP+: a group of components advances together on a shared tick.
    Level-output-to-level-input wiring takes effect within the same tick, along
    a graph with no cycles; any cycle passes through component-state and is
    delayed one tick (Lustre's pre). This fits games, embedded systems and
    shaders.
  - NEST+ <- INTERLEAVED LOCKSTEP: from outside, a lockstep group is one
    component, so systems are lockstep islands inside an interleaved sea.
    Examples: a lockstep game simulation inside interleaved networking; a
    microcontroller control loop alongside interleaved comms.
  - WIRING+: wiring declared once replaces TEA's hand-written wrapping of child
    messages
  - ROUTE+ <- WIRING DATA_PORTS: wiring attaches a route, a first-order tag or
    path, to each edge-output a child emits and strips it from the reply, so the
    reply reaches the right edge-input at any depth of nesting and no function
    crosses a port. A spike's recommended carrier is a message constructor the
    runtime makes; the type system sees a function and the runtime stores its
    data.
  - CYCLE_CHECK+ <- LOCKSTEP: Lustre detects cycles in lockstep wiring at
    compile time. Where the wiring language has a single feedback form through
    component-state (CYCLE_UNWRITABLE), a cycle without delay cannot be written,
    and no check is needed. Elsewhere, in Python and TS, detection is cheapest
    at runtime.
  - FAIL_POLICY+ <- INTERLEAVED SPEC_D3: a step-fn that throws is a defect. The
    runtime stops the component, records the error where an adapter cannot
    swallow it, and hands it to the supervisor, which restarts through init-fn
    (RESTART_SPLIT). An effect that fails expectedly, such as a rejected
    request, is an edge-input the interpreter makes. The TEA spec's D3 poses the
    same question, and its spikes recommend fail-stop for the unexpected throw.
- MAPPINGS+ <- IO COMPOSE: the five ports and two compositions applied to each
  intended domain -- ontology: domain-mapping
  - MAP_UI+: edge-inputs: clicks, keys, HTTP replies. Level-inputs: viewport
    size, current time. Edge-outputs: HTTP requests, navigation. Level-outputs:
    DOM, timer subscriptions.
  - MAP_GAME+: edge-inputs: key presses, packets, ticks. Level-inputs: gamepad
    axes, dt. Edge-outputs: one-shot sounds, network sends, saves.
    Level-outputs: draw list or scene graph and audio mix, interpolated at α
    (the fraction of the way between ticks). 3D programming fits the same way.
  - MAP_SHADER+: shaders are the level-only special case. A fragment shader is a
    pure project-fn over uniforms and varyings; a compute-shader ping-pong is a
    step-fn with no edge-inputs.
  - SHADER_PARALLEL+ <- MAP_SHADER: having no edge ports removes ordering
    constraints at the shader's I/O boundary. The parallelism itself comes from
    a level-output computed independently per element.
  - MAP_EMBEDDED+: edge-inputs: interrupts, UART receive. Level-inputs: GPIO and
    ADC readings. Edge-outputs: UART transmit, flash writes. Level-outputs: pin
    levels, PWM duty cycle.
  - MAP_CLI+: edge-inputs: argv (one occurrence), stdin lines, signals.
    Level-inputs: environment variables, tty size. Edge-outputs: stdout lines,
    file writes, exit code. Level-outputs: TUI screen, progress bar. Plain
    stdout is an edge-output; a TUI screen is a level-output.
  - MAP_BEAM+: edge-inputs: messages, timeouts, DOWN notices. Level-inputs:
    reads of ETS and persistent_term, made inline inside callbacks, so a trace
    of messages cannot replay them. Edge-outputs: sends, spawn. Level-outputs:
    timer and pubsub interest.
- TEA_RELATION+ <- IO COMPOSE MAPPINGS: where this design and Elm's TEA meet --
  ontology: tea-term
  - TEA_VOCAB+ <- SHAPE VIEW_IS_LEVEL_OUTPUT: TEA's terms, in this design's. The
    update function is step-fn, Model is component-state, Msg is edge-input, Cmd
    is edge-output, and view and subscriptions are level-outputs.
  - TEA_GAP: TEA has no level-inputs. Values like window size and current time
    arrive as messages, from subscriptions or tasks.
  - TEA_SUBSUMED+ <- SHAPE VIEW_IS_LEVEL_OUTPUT TEA_GAP: TEA is the
    edge-input-only special case of this design: one component whose view and
    subscriptions are level-outputs.
  - TEA_TREE+ <- INTERLEAVED SPEC_SERIAL: TEA's nested update, with its map and
    batch over commands and subscriptions, is interleaved composition with one
    global serial queue and addressing by nesting. TEA has no lockstep and no
    second queue.
  - D4_IS_LEVEL_INPUT+ <- TEA_GAP LEVEL_INPUT_ENCODING SPEC_D4: the TEA spec's
    open question D4 (is a synchronous read like the clock a command with a
    reply, or something lighter) is this design's choice between a level-input
    and an edge round trip. Its spikes recommend the read command, which is the
    edge round trip, and that suits the clock and random numbers; it leaves the
    high-rate, never-queued reads to the level-input.
- CONTRACT+ <- IO COMPOSE RECONCILIATION: the spec is a list of runtime and
  component rules, and conformance is checked by replay -- ontology:
  replay-trace, conformance
  - RUNTIME_RULES+ <- CONTRACT: what a runtime promises each component --
    ontology: nested-reply, in-flight
    - SERIAL+: step-fn runs serially per component, never concurrently with
      itself
    - NESTED_REPLY+ <- SERIAL SPEC_SERIAL SPEC_DRAIN: a reply that arrives while
      a step-fn call is running (a nested-reply, from an interpreter that
      answers synchronously) is queued as an edge-input and delivered after the
      call returns, in arrival order. The queue empties before level-outputs are
      reconciled. A nested-reply is never a nested step-fn call, which would
      break SERIAL.
    - ATOMIC_LEVEL_INPUT+: each step-fn call sees one atomic level-input, and
      the replay-trace records it
    - EDGE_OUTPUT_ORDER+ <- REQ_RESP NO_REPLAY: edge-outputs execute in the
      order emitted, at most once. An edge-output carrying a correlation-tag
      gets its outcome back as an edge-input, failure included; a
      fire-and-forget edge-output reports nothing. A runtime restart can leave
      an in-flight edge-output's fate unknown, and NO_REPLAY governs that case.
    - CANCEL_FATE? <- EDGE_OUTPUT_ORDER SPEC_CANCEL: what becomes of an
      in-flight edge-output when its component stops or restarts, and of a reply
      that arrives afterward? The TEA spec has the same hole: a command that
      never replies has no completion signal. An answer would state whether the
      late reply is dropped or delivered, and how the component learns that a
      correlation-tag will never be answered.
    - CONVERGE+ <- LEVEL_IDENTITY: level-outputs converge to project-fn applied
      to the current component-state and level-input, and intermediate values
      may be skipped. A level-output can change with the level-input alone, as
      time-interpolated rendering does. Convergence is judged by LEVEL_IDENTITY.
    - NO_REPLAY+ <- RESTART_SPLIT: on restart, the runtime re-applies
      level-outputs and never replays edge-outputs
  - CONFORMANCE+ <- CONTRACT: how an implementation is checked against the rules
    -- ontology: reference-component, trace-suite
    - REPLAY_TRACE+ <- DATA_PORTS: a replay-trace is a language-neutral JSON
      sequence of (edge-input, level-input, [edge-output], hash(level-output))
      records, one per step-fn call. DATA_PORTS makes every one of these values
      hashable and serializable.
    - TRACE_EQUIV+ <- REPLAY_TRACE KERNEL_EQUIV MC_TOOLS: two components are
      equivalent if they produce the same edge-outputs and level-output hashes
      on every input sequence. A trace-suite samples that relation. For a
      component built from the sibling kernel's combinators it can be proved;
      for any other it can be property-tested over generated input sequences
      (Hypothesis, Plausible).
    - COMPONENT_CONF+ <- REPLAY_TRACE PURE_STEP ROLLBACK FLOAT_REPLAY: a
      component conforms if replaying a replay-trace reproduces its edge-outputs
      and level-output hashes exactly
    - RUNTIME_CONF+ <- REPLAY_TRACE: a runtime conforms if, running a
      trace-suite of reference-components, it produces replay-traces that
      satisfy SERIAL, NESTED_REPLY, ATOMIC_LEVEL_INPUT, EDGE_OUTPUT_ORDER,
      CONVERGE and NO_REPLAY
    - FLOAT_REPLAY+: floating point that differs across platforms breaks
      bit-exact replay, and hash(level-output) admits no tolerance. So
      conformance requires bit-exact arithmetic (fixed point, or the same
      binary), or hashes taken over quantized values.
    - TRACE_SIZE+: high-rate level-inputs bloat replay-traces. Record a
      level-input only when step-fn or project-fn reads it, which requires an
      instrumented accessor for level-inputs.
  - PORTING+ <- CONTRACT: what a conforming runtime needs from a host language
    -- ontology: language-binding
    - C_BINDING+: in C, component-state is a struct and step-fn takes a pointer
      to it. Edge-outputs go into a fixed buffer the caller supplies, and
      edge-inputs and edge-outputs are tagged unions. The tagged unions are the
      type-safety loss PORTABLE allows.
    - LINEAR: a step-fn that mutates component-state in place is still a
      function from old component-state to new, provided nothing keeps a
      reference to the old one
    - BOUNDED_OUTPUT+ <- C_BINDING: a cap on edge-outputs per step-fn call means
      no heap allocation and analyzable worst-case execution time, which
      embedded systems need
    - SNAPSHOT_OPT+ <- LINEAR: large component-state forces in-place updates,
      which conflicts with rollback and time-travel debugging, so the spec names
      snapshotting as an optional capability
- KERNEL_RELATION+ <- COMPOSE CONFORMANCE TEA_RELATION: how this design meets
  the sibling Lean kernel, which proves facts about lockstep machines --
  ontology: kernel-term
  - KERNEL_AS_LOCKSTEP+ <- LOCKSTEP KERNEL_CORE: a lockstep group is a
    kernel-term: seq, par and a feedback register are the kernel's four
    combinators, and the group normalizes to one register around one pure
    function. The kernel is the lockstep layer's proved core, and nothing in it
    is the interleaved layer's: `seq` and `par` advance both parts within one
    tick (KERNEL_SYNC).
  - CYCLE_UNWRITABLE+ <- LOCKSTEP KERNEL_FEEDBACK: define lockstep feedback as a
    single form that includes the register, as the kernel does, so a cycle
    without delay cannot be written. LOCKSTEP's "any cycle is delayed one tick"
    then holds by construction.
  - EDGE_AS_OPTION+ <- LOCKSTEP KERNEL_TYPES: in lockstep, an edge port is a sum
    type, absent or present on each tick, and a level port is a plain value.
    Components are then terms over sums and products, with no new kernel
    constructor. One occurrence per tick is what a sum carries; several need a
    list type, which the finite kernel lacks (FINITE_GAP).
  - FINITE_GAP?: how does a component with unbounded state (pending requests,
    strings, maps) relate to a kernel whose types are finite? An answer would
    state which part of a component the kernel can carry (a finite control
    skeleton, with the unbounded data outside it) and which proofs survive the
    split. A candidate answer is an extended finite state machine (EFSM): the
    kernel holds a finite control skeleton, and the unbounded data lives outside
    it, reached through guards (kernel inputs that report predicates on the
    data) and actions (kernel outputs that name data updates). Proofs then cover
    the control skeleton for every data value the guards abstract.
  - SOUND_PASSES+ <- KERNEL_AS_LOCKSTEP KERNEL_PASS KERNEL_DECEQ: an optimizer
    pass over lockstep components carries a proof that it preserves TRACE_EQUIV,
    because it is a kernel pass. This is stronger than the sampled conformance
    of TRACE_EQUIV, and available to the kernel-term fragment only. An external
    optimizer joins by having its result confirmed by the kernel's equivalence
    checker, which is feasible only for components of small state, and whose own
    correctness theorem is still unproved.
  - SUBSTITUTION+ <- KERNEL_CONGRUENCE TRACE_EQUIV: in the kernel fragment,
    replacing a component by a TRACE_EQUIV one, anywhere inside a lockstep
    composition, preserves the composition's TRACE_EQUIV. A component is then
    checked once and holds in every lockstep context. Nothing here shows the
    same for interleaved composition (INTERLEAVED_AS_SCHEDULED).
  - INTERLEAVED_AS_SCHEDULED? <- KERNEL_SYNC EDGE_AS_OPTION INTERLEAVED: can
    interleaved composition be written as a kernel-term? The sketch: components
    sit in a lockstep `par`, each edge port is a sum (EDGE_AS_OPTION), and an
    extra scheduler input chooses which component sees its edge-input on a tick
    and which sees an absence. TRACE_EQUIV, which quantifies over every input
    sequence, then quantifies over every schedule, as IOA's interleaving
    semantics does. An answer would be a two-component example written this way,
    with the commutation law of two independent components proved.
  - CAUSAL_PREFIX+ <- REPLAY_TRACE KERNEL_CAUSAL: the kernel proves that one
    output is produced per input and that the first k outputs depend only on the
    first k inputs. For a replay-trace this means one record per step-fn call,
    and that a recorded prefix fixes the outputs of that prefix, so a trace can
    be checked incrementally and a divergence located at its first differing
    record.
  - TIMING_RELATIONS?: TRACE_EQUIV equates traces tick by tick. CONVERGE lets a
    runtime skip intermediate level-output values, and a registered output
    arrives a tick late, so neither is a TRACE_EQUIV. The kernel lists a
    delay-shifted equivalence as open (KERNEL_TIMING). An answer would define
    the coarser relation (equality after dropping skipped or repeated level
    values) and show it is a congruence for lockstep composition.
  - KERNEL_ORACLE+ <- KERNEL_EXEC TRACE_EQUIV: for a component written as a
    kernel-term, the kernel's executable `run` is a reference for its
    replay-traces. An implementation in Python or C is checked by feeding
    generated input sequences to both and comparing outputs, with no
    hand-written expected values. That is a concrete form of SPECCED's "easily
    checked", for the fragment. The cost: a JSON trace exporter, which the
    kernel has not written (its exporters are deferred).
  - FINITE_CODEGEN? <- EDGE_AS_OPTION KERNEL_CORE KERNEL_LAZY C_BINDING: can a
    kernel-term compile mechanically to C_BINDING's shape? The normal form is
    one register around one pure function over finite types, so component-state
    is an enumeration, step-fn a case analysis, and edge-outputs are bounded by
    construction (BOUNDED_OUTPUT holds for free). An answer would be a generated
    C component that passes the same trace-suite as a hand-written Python one,
    and reports its size, because normalizing multiplies state spaces.
  - RULES_AS_TRACE_PREDICATES? <- RUNTIME_RULES REPLAY_TRACE KERNEL_EXEC: can
    the runtime rules (SERIAL, NESTED_REPLY, EDGE_OUTPUT_ORDER, NO_REPLAY) be
    stated as predicates over replay-traces, in Lean or in a small checker, so
    that the spec's runtime half has a formal checker as well? The rules concern
    a runtime's behavior around components, which the kernel does not model; a
    trace is a plain list of records, so the predicates are definable. An answer
    would be SERIAL and EDGE_OUTPUT_ORDER written as predicates and one runtime
    trace checked against them.
  - TEA_BASIS? <- TEA_SUBSUMED TEA_ALT_PROOF KERNEL_TYPES KERNEL_FN_DATA
    FINITE_GAP: what formal basis does a design satisfying TEA_ALT stand on? A
    TEA program's model holds unbounded data (strings, lists, records) and its
    update is a function the author writes in the host language. The kernel's
    types are finite and its pure functions are data. The user's ruling picks
    one of the candidates below.
    - BASIS_KERNEL_DIRECT+ <- KERNEL_TYPES KERNEL_FN_DATA: TEA programs are
      kernel-terms. Recommended against: the kernel cannot hold a model with a
      string or a list, and an author cannot write `update` as host code, so it
      serves only the finite fragment.
    - BASIS_KERNEL_GENERAL+ <- KERNEL_TYPES KERNEL_FN_DATA KERNEL_CONGRUENCE
      KERNEL_DECEQ: generalize the kernel by replacing its closed type universe
      and its `Fn` data with a parameter, the host's types and functions, and
      keep the four combinators and the trace theory. Congruence, bisimulation
      and the normal form plausibly carry over, since the normal form needs no
      table once functions are opaque. `decEq`, `Fn.ofFun`, the cost model and
      enumeration do not. It gives up the reasons for D-004 and D-005 and
      reopens their proofs. Not verified.
    - BASIS_THIN_BRIDGED+ <- KERNEL_EQUIV KERNEL_NONDET DATA_PORTS TEA_SUBSUMED:
      front-runner. TEA_ALT stands on a separate, thin basis: a component is
      init-fn, step-fn and project-fn over host types, with edge and level
      ports, effects as data (DATA_PORTS), the runtime rules, and trace
      equivalence defined as the kernel defines it, by agreement on every input
      sequence. A bridge takes a component whose types are finite to a
      kernel-term, so SOUND_PASSES and SUBSTITUTION cover that fragment. The
      kernel's own precedent is nondeterminism, which stays out as a sibling
      library with its own term type and a function into the core
      (KERNEL_NONDET). TEA_ALT's validity is an embedding of TEA programs, a
      statement over unbounded types, which this basis can state and the kernel
      as it stands cannot. The kernel's proofs stay intact.
- PROOFS+ <- MVC_GEN CONTRACT KERNEL_RELATION: one proof of existence per
  attribute of MVC_GEN, and the plan that supplies them -- ontology:
  proof-of-existence
  - ASSURANCE_GRADES+ <- SOUND_PASSES SUBSTITUTION TRACE_EQUIV COMPONENT_CONF
    MC_TOOLS: FORMAL's "highly amenable" is met in three grades, each cheaper
    and promising less. Proved: kernel-term components (SOUND_PASSES,
    SUBSTITUTION). Checked: any component, by exhaustive or property-based
    exploration against a model (MC_TOOLS, TLA+). Sampled: any component or
    runtime, by trace-suite conformance (COMPONENT_CONF). A claim about this
    design says which grade it holds at. This answers FORMAL for the whole
    design without claiming proofs the kernel cannot give (FINITE_GAP,
    INTERLEAVED_AS_SCHEDULED, TIMING_RELATIONS).
  - SPECCED_PROOF+ <- COMPONENT_CONF RUNTIME_CONF KERNEL_ORACLE: SPECCED is met
    by COMPONENT_CONF and RUNTIME_CONF, in the same shape as the CommonMark spec
    tests
  - PORTABLE_PROOF+ <- C_BINDING SPECCED_PROOF: one replay-trace suite passing
    on both a Python and a C runtime demonstrates PORTABLE. The two sit at
    opposite ends (dynamic and garbage-collected; static with no allocation), so
    a TS runtime adds no new evidence.
    - PORTABLE_FROM_TEA_ALT+ <- TEA_ALT_PROOF PORTABLE_PROOF KERNEL_NO_EXPORT:
      solving TEA_ALT supplies PORTABLE's design but not its proof. A TEA_ALT
      design that fixes data-only ports and a language-neutral replay-trace spec
      reduces PORTABLE to writing one runtime and translating components per
      language. It supplies neither the runtimes nor the translations. Lowering
      kernel-terms to transistors is a different target: it covers finite
      components only, and no exporter exists (KERNEL_NO_EXPORT), so it is not
      evidence for PORTABLE in Python, TS and C.
  - TEA_ALT_PROOF+ <- TEA_SUBSUMED V0_PLAN TRACE_SIZE: TEA_ALT is demonstrated
    by reimplementing Elm's counter-plus-HTTP example and matching Elm's version
    in size and in replay fidelity. TEA_SUBSUMED alone does not demonstrate it:
    TEA's all-messages rule makes replay trivial, and this design pays for
    level-inputs with TRACE_SIZE's instrumented accessor.
  - FORMAL_PROOF+ <- TLA_MAP IOA SCADE P_LANG MC_TOOLS ASSURANCE_GRADES V0_PLAN:
    the pattern is amenable to formal methods: IOA covers interleaved
    composition, SCADE lockstep composition, P_LANG production use, and MC_TOOLS
    checking of real code. The sibling kernel is a proved instance for the
    lockstep fragment. V0_PLAN's checked component carries the demonstration to
    this design.
  - V0_PLAN+ <- V0_EXISTENCE: the minimal version zero has four parts, one per
    attribute:
    - a one-page spec plus the replay-trace schema (SPECCED)
    - an interleaved runtime in Python and a lockstep, no-malloc runtime in C,
      passing the same replay-trace suite (PORTABLE)
    - one small component, such as a debounced button with a timeout, run on
      both runtimes and checked with Hypothesis or TLA+ (FORMAL)
    - a reimplementation of Elm's counter-plus-HTTP example (TEA_ALT)
- LITERATURE: published work this design leans on, proper nouns last --
  ontology: ioa, scade, p-lang, mc-tools, rollback, sans-io, efsm
  - IOA: I/O automata (Lynch & Tuttle, 1987) give a compositional theory for
    interleaved components
  - SCADE: SCADE, built on Lustre, has a code generator qualified under DO-178C
    for avionics
  - P_LANG: the P language is used for production protocols and drivers at
    Microsoft and AWS
  - MC_TOOLS: Erlang QuickCheck's eqc_statem, Hypothesis's RuleBasedStateMachine
    and Rust's stateright all model-check or property-test code shaped like a
    state machine
  - ROLLBACK: lockstep and rollback netcode (GGPO) work only with a
    deterministic step over recorded inputs
  - SANS_IO: sans-IO libraries such as Python's h11 show that protocol logic
    with effects as data is practical in a dynamic language
  - EFSM: extended finite state machines pair a finite control with data
    variables, and gate transitions on guards over the data and perform actions
    that update it
- SIBLING_WORK: what two other efforts in this repository established, read from
  their prose on 2026-12-02 (paths relative to `docs/dev/`) -- ontology:
  tea-spec, mealy-kernel
  - SPEC_SERIAL: `SPEC.md` F8: messages are processed one at a time, in dispatch
    order, with no re-entrancy; subscriptions are reconciled, and `render` is
    called, only once the queue is empty
  - SPEC_DRAIN: the design-space spikes (`design-space-exploration.md`,
    hypotheses 7 and 8) found that a handler's synchronous reply must enqueue
    into the running loop, that ordering then needs no microtask, and that
    running `update` in the adapter's stack lets its bugs be swallowed
  - SPEC_FUNCTIONS: `claims.kb/decisions.kb/reply-routing.md`: a command that
    holds a function is not plain data and cannot be compared by equality; the
    recommended route (open, agent-signed) is a message constructor that the
    runtime stores as data
  - SPEC_D4: `SPEC.md` D4 asks whether a synchronous read is a command with a
    reply or something lighter; `claims.kb/decisions.kb/sync-reads.md`, open,
    recommends the read command, with thin evidence
  - SPEC_D3: `SPEC.md` D3 asks what happens when a handler throws;
    `claims.kb/decisions.kb/failure-policy.md`, open, recommends fail-stop,
    built in both Python and TypeScript
  - SPEC_SUB_IDENTITY: hypothesis 5 in `design-space-exploration.md`: structural
    identity of subscriptions held, with limits on which values make a sound
    identity; sharing across routes is an open decision
  - SPEC_CANCEL: hypothesis 9 in `design-space-exploration.md`, held: a command
    that never replies has no completion signal, and replies arriving after
    cancel or stop have no stated fate
  - SPEC_RESOURCE: hypothesis 10 in `design-space-exploration.md`: the spec has
    no term for a resource, and a closure-holding factory leaks it, whereas a
    subscription can own it
  - KERNEL_CORE: `mealy-machine-discussion/docs/decisions.md` D-002, D-003 and
    `Mealy/Term.lean`: the kernel's terms are built from `arr`, `seq`, `par` and
    `loopD`, and every term normalizes to one `loopD` around one `arr`
    (`normalize_correct`, proved, `Mealy/Normalize.lean`)
  - KERNEL_SYNC: `Mealy/Semantics.lean`: one `step` takes an input and a state
    and returns an output and a next state. `seq` feeds the first part's output
    to the second within the same tick, and `par` advances both parts on every
    tick, so the kernel has synchronous composition only
  - KERNEL_FEEDBACK: D-003: there is no bare `loop` or `delay`; delay is `loopD`
    around a swap, so a combinational cycle cannot be written and the semantics
    needs no fixpoint
  - KERNEL_TYPES: D-004 and D-014: types are finite (`unit`, `sum`, `prod`), by
    the owner's ruling that the goal is general facility in reasoning and
    hardware is its extreme case
  - KERNEL_FN_DATA: D-005: the pure parts of a machine are data (`Fn`), not host
    closures, so they can be inspected, compared and costed
  - KERNEL_EQUIV: D-007: equality of machines is trace equivalence, for every
    input list, with bisimulation as a proof technique
  - KERNEL_PASS: D-010: an optimizer pass bundles a rewrite with a proof that it
    preserves trace equivalence (`Mealy/Opt.lean`). `docs/laws.md` reports every
    law but `decEq_correct` as proved on Lean 4.36.0; `lake build` was not run
    here.
  - KERNEL_CONGRUENCE: `Mealy/Equiv.lean`: trace equivalence is an equivalence
    relation and a congruence for `seq`, `par` and `loopD`, proved through
    bisimulation (`bisim_iff_traceEq`)
  - KERNEL_CAUSAL: `Mealy/Semantics.lean`: `run_length`, one output per input,
    and `run_causal`, equal input prefixes give equal output prefixes, are
    proved
  - KERNEL_DECEQ: `Mealy/Equiv.lean`: `decEq` decides trace equivalence by
    exploring reachable pairs of states, with a fuel bound of the product of the
    two state sizes. Its correctness theorem `decEq_correct` is `sorry`, and
    `Pass.checked` rests on it
  - KERNEL_TIMING: `docs/decisions.md` O-001: equivalence that shifts timing, as
    Moore/Mealy conversion and registered outputs do, needs a second relation
    and is open
  - KERNEL_EXEC: D-006 and `Mealy/Semantics.lean`: the semantics is a computed
    state type, initial state and step function, with no streams, so `run`
    executes on finite input lists and doubles as the simulator. `docs/laws.md`
    records `Mealy/Example.lean` printing the example's trace
  - KERNEL_LAZY: D-009: `normalize` multiplies component state spaces, so passes
    work on factored terms and normalization is for proofs and export
  - KERNEL_NONDET: D-011: the kernel is deterministic; nondeterminism, if
    needed, is a sibling library with its own term type and a `determinize`
    function into the core
  - KERNEL_NO_EXPORT: D-013 and `Mealy/`: exporters (to hardware or elsewhere)
    are deferred, and the modules `Ty`, `Fn`, `Term`, `Derived`, `Semantics`,
    `Equiv`, `Laws`, `Normalize`, `Opt` and `Example` include none. D-014
    removed the kernel's `bit` and `nand` so as not to commit it to circuits,
    with a backend free to lay a `sum` out in bits
