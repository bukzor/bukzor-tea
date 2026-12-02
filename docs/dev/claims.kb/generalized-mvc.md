# Claim ledger: generalizing MVC

2026-12-02. How to read it:

- `!` records the user's ruling, sensatim: the meaning is the user's, the
  wording the agent's.
- `+` is an agent judgment. It stands until vetoed.
- Bare is a checkable fact, or a claim that follows from its premises. The
  literature facts (IOA, SCADE, P_LANG, MC_TOOLS, ROLLBACK, SANS_IO) have not
  been checked against sources.
- `<-` names the claims a claim rests on. An indented claim may use the words
  coined (`ontology:`) by the claims above it.
- Coined words are hyphenated compounds (`edge-input`, `step-fn`) wherever a
  plain word would also occur in ordinary prose. The ontology checker reads a
  hyphenated compound as one token, so a grep for it finds only the places
  that use the coined sense.

- MVC_GEN!: a generalization of MVC that can apply to any subsystem
  - DOMAINS!: intended applications: games, 3D programming, shaders (listed
    tentatively, with a question mark), UI, embedded systems, CLI, and
    networking (think: Erlang's BEAM)
  - SHADERS+ <- MAP_SHADER V0_EXISTENCE: shaders are in scope, as the
    level-only case. Including them costs nothing at version zero, because
    V0_EXISTENCE asks for proof per attribute, not per domain.
  - V0_EXISTENCE!: at version zero, the attributes below need only proof of
    existence, not actual existence
  - FORMAL!: highly amenable to formal methods, and to informal reasoning
  - TEA_ALT!: a valid alternative to Elm's TEA
  - PORTABLE!: implementable in many languages, including Python, TS and C,
    possibly with some loss of compile-time type safety
    - SPECCED!: has a spec that implementations can easily be checked against
- MACHINE+ <- MVC_GEN: a subsystem is a Mealy machine (output depends on state
  and input) whose effects are data, interpreted by a separate runtime.
  Declined alternative: frameworks whose callbacks perform I/O directly. --
  ontology: component, runtime, component-state, init-fn, step-fn
  - PURE_STEP+: step-fn is total (defined for every input) and deterministic.
    It never reads a clock, entropy or I/O. Time arrives as input; randomness
    is a seed kept in component-state or entropy supplied as input.
  - PRIOR_ART+: TEA, gen_server, sans-IO protocol libraries, Lustre and
    fixed-timestep game loops all share the Mealy shape. Only TEA, sans-IO and
    Lustre also keep effects as data: gen_server callbacks and typical game
    loops perform I/O inline.
  - TLA_MAP: init-fn and step-fn correspond directly to TLA+'s Init and Next
  - IO+ <- MACHINE: every input and output port is either edge or level --
    ontology: edge, level, edge-input, level-input, edge-output,
    level-output, port, project-fn, reconcile
    - SHAPE+ <- NAMED_PORTS: the three functions' signatures:
      - init-fn : () → (component-state, [edge-output])
      - step-fn : (component-state, edge-input, level-input) →
        (component-state, [edge-output])
      - project-fn : (component-state, level-input) → level-output, one
        project-fn per level-output port
    - EDGE_LEVEL+: an edge port carries occurrences that each matter, exactly
      once and in order. A level port carries a current value, where
      intermediate values may be skipped. Every input is an edge-input or a
      level-input; every output is an edge-output or a level-output.
    - SOURCE_PORTS+: edge or level is a property of a port, not of a physical
      source. One keyboard can feed an edge-input port (key-downs) and a
      level-input port (which keys are held).
    - MVC_SPLIT+: classical MVC's controller splits in two. Decoding raw input
      into domain edge-inputs becomes an adapter, either in the runtime or as an
      upstream component. Applying those edge-inputs becomes step-fn.
    - VIEW_IS_LEVEL_OUTPUT+: TEA's view and subscriptions are both
      level-outputs. Subscriptions are a view whose audience is the runtime.
    - NAMED_PORTS+: each level-output port has its own project-fn, so the
      runtime can compute each at its own rate (audio at 48 kHz, video at
      60 Hz).
    - RECONCILE+: the runtime realizes each level-output by reconciliation:
      compare the latest level-output with what is currently in place, then
      apply the difference. Instances: VDOM diffing, immediate-mode redraw (the
      trivial reconciler), GPIO register writes, Kubernetes controllers.
    - RESTART_SPLIT+ <- EDGE_LEVEL RECONCILE: edge versus level is a difference
      in meaning, not an optimization. After a restart, the runtime re-derives
      and re-applies level-outputs and never replays edge-outputs. BEAM, though
      built on edges alone, already makes this split implicitly: a restarted
      process's init/1 re-creates its monitors, timers and registrations, and
      no message is resent. Kubernetes chose level-triggered reconciliation for
      the same reason.
    - REQ_RESP+: request/response is an edge-output carrying a correlation tag,
      with the result arriving later as an edge-input. gen_server's call and
      TEA's Cmd Msg tagger are sugar over this.
    - TEA_GAP: TEA has no level-inputs. Values like window size and current
      time arrive as messages, from subscriptions or tasks.
    - TEA_SUBSUMED+ <- SHAPE VIEW_IS_LEVEL_OUTPUT TEA_GAP: TEA is the
      edge-input-only special case of this design: one component whose view and
      subscriptions are level-outputs.
    - TEA_ALT_PROOF+ <- TEA_SUBSUMED V0_PLAN TRACE_SIZE: TEA_ALT is
      demonstrated by reimplementing Elm's counter-plus-HTTP example and
      matching Elm's version in size and in replay fidelity. TEA_SUBSUMED alone
      does not demonstrate it: TEA's all-messages rule makes replay trivial,
      and this design pays for level-inputs with TRACE_SIZE's instrumented
      accessor.
    - MAP_UI+: edge-inputs: clicks, keys, HTTP replies. Level-inputs: viewport
      size, current time. Edge-outputs: HTTP requests, navigation.
      Level-outputs: DOM, timer subscriptions.
    - MAP_GAME+: edge-inputs: key presses, packets, ticks. Level-inputs:
      gamepad axes, dt. Edge-outputs: one-shot sounds, network sends, saves.
      Level-outputs: draw list or scene graph and audio mix, interpolated at α
      (the fraction of the way between ticks). 3D programming fits the same
      way.
    - MAP_SHADER+: shaders are the level-only special case. A fragment shader is
      a pure project-fn over uniforms and varyings; a compute-shader ping-pong
      is a step-fn with no edge-inputs.
    - SHADER_PARALLEL+ <- MAP_SHADER: having no edge ports removes ordering
      constraints at the shader's I/O boundary. The parallelism itself comes
      from a level-output computed independently per element.
    - MAP_EMBEDDED+: edge-inputs: interrupts, UART receive. Level-inputs: GPIO
      and ADC readings. Edge-outputs: UART transmit, flash writes.
      Level-outputs: pin levels, PWM duty cycle.
    - MAP_CLI+: edge-inputs: argv (one occurrence), stdin lines, signals.
      Level-inputs: environment variables, tty size. Edge-outputs: stdout
      lines, file writes, exit code. Level-outputs: TUI screen, progress bar.
      Plain stdout is an edge-output; a TUI screen is a level-output.
    - MAP_BEAM+: edge-inputs: messages, timeouts, DOWN notices. Level-inputs:
      reads of ETS and persistent_term, made inline inside callbacks, so a trace
      of messages cannot replay them. Edge-outputs: sends, spawn.
      Level-outputs: timer and pubsub interest.
    - COMPOSE+ <- IO: components compose through two operators that nest --
      ontology: lockstep, interleaved, island
      - INTERLEAVED+: interleaved actors. Edge-outputs are wired to other
        components' edge-inputs by address, and supervision is the runtime's
        policy when step-fn fails. This fits UI and networking.
      - LOCKSTEP+: a group of components advances together on a shared tick.
        Level-output-to-level-input wiring takes effect within the same tick,
        along a graph with no cycles; any cycle passes through component-state
        and is delayed one tick (Lustre's pre). This fits games, embedded
        systems and shaders.
      - NEST+ <- INTERLEAVED LOCKSTEP: from outside, a lockstep group is one
        component, so systems are lockstep islands inside an interleaved sea.
        Examples: a lockstep game simulation inside interleaved networking; a
        microcontroller control loop alongside interleaved comms.
      - WIRING+: wiring declared once replaces TEA's hand-written wrapping of
        child messages
      - CYCLE_CHECK+: Lustre detects cycles in lockstep wiring at compile time.
        In Python and TS, detection is cheapest at runtime.
    - CONTRACT+ <- IO COMPOSE: the spec is a list of runtime and component
      rules, and conformance is checked by replay -- ontology: replay-trace,
      conformance
      - SERIAL+: step-fn runs serially per component, never concurrently with
        itself
      - ATOMIC_LEVEL_INPUT+: each step-fn call sees one atomic level-input, and
        the replay-trace records it
      - EDGE_OUTPUT_ORDER+ <- REQ_RESP NO_REPLAY: edge-outputs execute in the
        order emitted, at most once. An edge-output carrying a correlation tag
        gets its outcome back as an edge-input, failure included; a
        fire-and-forget edge-output reports nothing. A runtime restart can
        leave an in-flight edge-output's fate unknown, and NO_REPLAY governs
        that case.
      - CONVERGE+: level-outputs converge to project-fn applied to the current
        component-state and level-input, and intermediate values may be
        skipped. A level-output can change with the level-input alone, as
        time-interpolated rendering does.
      - NO_REPLAY+ <- RESTART_SPLIT: on restart, the runtime re-applies
        level-outputs and never replays edge-outputs
      - REPLAY_TRACE+: a replay-trace is a language-neutral JSON sequence of
        (edge-input, level-input, [edge-output], hash(level-output)) records,
        one per step-fn call
      - COMPONENT_CONF+ <- REPLAY_TRACE PURE_STEP ROLLBACK FLOAT_REPLAY: a
        component conforms if replaying a replay-trace reproduces its
        edge-outputs and level-output hashes exactly
      - RUNTIME_CONF+ <- REPLAY_TRACE: a runtime conforms if, running a suite of
        reference components, it produces replay-traces that satisfy SERIAL,
        ATOMIC_LEVEL_INPUT, EDGE_OUTPUT_ORDER, CONVERGE and NO_REPLAY
      - SPECCED_PROOF+ <- COMPONENT_CONF RUNTIME_CONF: SPECCED is met by
        COMPONENT_CONF and RUNTIME_CONF, in the same shape as the CommonMark
        spec tests
      - C_BINDING+: in C, component-state is a struct and step-fn takes a
        pointer to it. Edge-outputs go into a fixed buffer the caller supplies,
        and edge-inputs and edge-outputs are tagged unions. The tagged unions
        are the type-safety loss PORTABLE allows.
      - LINEAR: a step-fn that mutates component-state in place is still a
        function from old component-state to new, provided nothing keeps a
        reference to the old one
      - BOUNDED_OUTPUT+ <- C_BINDING: a cap on edge-outputs per step-fn call
        means no heap allocation and analyzable worst-case execution time,
        which embedded systems need
      - PORTABLE_PROOF+ <- C_BINDING SPECCED_PROOF: one replay-trace suite
        passing on both a Python and a C runtime demonstrates PORTABLE. The two
        sit at opposite ends (dynamic and garbage-collected; static with no
        allocation), so a TS runtime adds no new evidence.
      - SNAPSHOT_OPT+ <- LINEAR: large component-state forces in-place updates,
        which conflicts with rollback and time-travel debugging, so the spec
        names snapshotting as an optional capability
      - FLOAT_REPLAY+: floating point that differs across platforms breaks
        bit-exact replay, and hash(level-output) admits no tolerance. So
        conformance requires bit-exact arithmetic (fixed point, or the same
        binary), or hashes taken over quantized values.
      - TRACE_SIZE+: high-rate level-inputs bloat replay-traces. Record a
        level-input only when step-fn or project-fn reads it, which requires an
        instrumented accessor for level-inputs.
      - V0_PLAN+ <- V0_EXISTENCE: the minimal version zero has four parts, one
        per attribute:
        - a one-page spec plus the replay-trace schema (SPECCED)
        - an interleaved runtime in Python and a lockstep, no-malloc runtime in
          C, passing the same replay-trace suite (PORTABLE)
        - one small component, such as a debounced button with a timeout, run on
          both runtimes and checked with Hypothesis or TLA+ (FORMAL)
        - a reimplementation of Elm's counter-plus-HTTP example (TEA_ALT)
- IOA: I/O automata (Lynch & Tuttle, 1987) give a compositional theory for
  interleaved components
- SCADE: SCADE, built on Lustre, has a code generator qualified under DO-178C
  for avionics
- P_LANG: the P language is used for production protocols and drivers at
  Microsoft and AWS
- MC_TOOLS: Erlang QuickCheck's eqc_statem, Hypothesis's RuleBasedStateMachine
  and Rust's stateright all model-check or property-test code shaped like a
  state machine
- ROLLBACK: lockstep and rollback netcode (GGPO) work only with a deterministic
  step over recorded inputs
- SANS_IO: sans-IO libraries such as Python's h11 show that protocol logic with
  effects as data is practical in a dynamic language
- FORMAL_PROOF+ <- TLA_MAP IOA SCADE P_LANG MC_TOOLS V0_PLAN: the pattern is
  amenable to formal methods: IOA covers interleaved composition, SCADE
  lockstep composition, P_LANG production use, and MC_TOOLS checking of real
  code. V0_PLAN's checked component carries the demonstration to this design.
