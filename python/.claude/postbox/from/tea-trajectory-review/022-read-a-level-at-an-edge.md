# 022: `Sampled` reads a level at an edge

From the session `tea-trajectory-review`, 2026-12-06, at the owner's request
("please update the owning agent"). **Standing: a peer's claim.** The owner
asked for the argument ("Please convince me") and then for this relay; they
have not ruled for it. Whether 022's brief changes is the coordinator's and the
owner's to say.

## The claim

Unit 022's frame is right and survives: every subscription is a mealy machine,
the reference is generic and names no kind, sources end the regress. One thing
in the brief is wrong: the instance it generalizes from. It gives `Sampled`'s
machine as "at a frame it causes `Read(Time)`; at the reading it gives
`Sample(reading, frame)`". That keeps the gap the coordinator's ruling on 021
names as the fault (other events may pass between asking and getting).

Proposed amendment, one place: a subscription's mealy machine is given each
event together with a reading of the dense sources it names. `Read` leaves the
definition. The program stays edge-only.

## The argument

1. A mealy machine takes one input per step. The briefed `Sampled` machine
   takes two per sample (a `Frame`, then a `Time`), with a waiting state
   between.
2. Other events either can arrive between those steps or cannot. If they can,
   the answer depends on how long the reading took: the fault 021 found. If
   they cannot, a host law forbids it (the brief's question 3: "a reading
   asked for is answered before any other event").
3. Under that law nothing can observe the waiting state. A two-step machine
   whose middle state is unobservable is a one-step machine whose input is the
   pair (the event, the reading now): an edge-input with a level-input, the
   ledger's SHAPE, which `Tea/Ports.lean` already holds.
4. So the same fact (`Time` is readable at the moment of an event) is stated
   either as an input type or as a protocol plus a law. As a type:
   `Sampled`'s meaning is stateless and one line; there is no host law to
   carry as a hypothesis; the brief's questions 2 (state dropped while
   waiting) and 3 (order between subscriptions) cannot arise; the reading is
   taken at the event's turn, the only option; the relation to the pump is
   near-definitional.
5. The pump is already this model: `Pump.read` causes the `Read`, asserts one
   event was appended, and pops it, inside the event's turn. The ruling on 021
   says the definition changes to match the pump.

## A check 022 can run

The brief asks for a sketch of a debounce. With the level: `step(last, key,
now)`, one step, state for the one thing it remembers. As briefed: two steps
per key, a waiting state, and the host law.

## Where it may be wrong

- The owner said of the edge-only layer as an internal detail, "i like the
  sound of this". The reply: edge-only does not give one kind of source;
  `host.py` already calls `Time` "a dense source: there is one only when it is
  read". The second kind exists either way.
- "No level-input" is item 1 of the plan's "For the owner", unruled. The
  owner's rulings need it absent from the program, which this keeps.
- A source whose reading truly takes time is a cause and an `Each` of its
  result, as today; not `Sampled`'s.
- Unverified: that `Tea/Ports.lean`'s `Level` fits as stated; read from the
  formalization todo, not from the Lean.
