# The spec: a tea machine, its pump, and its traces

The design is the Python under [`python/`][python]; this page states it, in the
order a reader needs its terms, and names the file that holds each. A
formalization or another binding starts here and checks against the Python. Two
programs are carried the whole way: [the asker][ask], which causes events that
have results, and [the pausable canvas][canvas], which reads the time.
Elm's counter and HTTP example, side by side, have one trace: `counter-and-book/traces/`.
Two fixtures of the tests that sample a source they drop and take up again,
`HeldAgain` across two events and `HeldAgainWithinAnEvent` within one, have one
each: `held-again/traces/`.

## Events and sources

An event is a value, of a frozen dataclass: something that happened, once. A
value is immutable all through, compared by its key, and hashable (`is_value`
and `key`, in [`tea/core/machine.py`][machine]), so that a run counts it once and a
record of it stays true: a frozen dataclass that holds a list is not one. Two
values are equal when their keys are: when they are of one class and their
parts are equal, a sequence's items in order, a set's members, a dict's items,
a dataclass instance's fields; a tuple and a list are both sequences, a set and
a frozenset both sets. Anything else is equal by its `==`, but that `nan` is
equal to itself. So `True`, `1` and `1.0` are three values at any depth, as in
a binding of another language, a class is equal to itself alone, and two
classes of one bare name are two. The types say
part of it: a host and a pump take each event as an `Event`, a hashable
instance of a dataclass, so the checker refuses an event of a class that is
not hashable, as a dataclass not frozen, and what is no event, as a class given
for its instance or `None` ([`tea/host/test_host_refused.py`][test-host-refused]). They
cannot say what an event holds,
and the pump asserts the rest of each event as it is appended
([the pump](#the-pump), rule 1). A program is given messages, what its
subscriptions give: events, or values made of them, as `Sampled` gives a
`Sample` ([the canvas][canvas]). It causes events, and meets nothing else. A
part of a program is handed what its parent hands it, which need not be events:
the canvas's help is handed actions.

A source is a class of events that a host can give (`Source`, in
[`tea/core/machine.py`][machine]). An event of a source is an instance of it, in no
place or in places at any depth ([composition](#composition)):
`Placed(0, Doubled(5, 10))` is an event of `Doubled`. So no event is of a place
class. Where a class of events is named, as a source or as a performer's
class, a place class is refused as it is named, and so are a subscripted
generic (`Result[int]`) and a protocol, which `isinstance` refuses or tests by
structure alone: the type `type[...]` says none of these (`refuse_unless_class_of_events`, tested by
`it_refuses_a_class_of_no_events_naming_it` in
[`tea/core/machine_test.py`][machine-test]). Every host gives `Started`
([`tea/core/started.py`][started]) once, before any other event but the readings it gives
just before it, as before every event. The world's clock is a source like
any other: its events are its readings, `Time(now)`
([`tea/core/clock.py`][clock]), where `now` is an `Instant` in whole milliseconds. A
browser host's are in [`tea/browser.py`][browser]: `KeyDown(key)` and
`Frame()`. A program may name its own: the asker's `Ask` and `Doubled`.

A source is the stream of all its events, and what a subscription is given is
defined over the streams of all sources: its machine stepped at every event, in
order. A dense source is one with more events than a program could be given:
the clock, whose reading changes every instant. So `Each(Time)` is given a
reading at every instant: it means that, though no host could give it.
`Sampled(Time, at=X)` is given, at each event of `X`, the latest reading, as an
oscilloscope samples a voltage at each trigger.

A host may leave out any event that no subscription held at its turn could tell
was left out, and no other: the program is then given what the streams of every
event would give it. Nothing in that definition mentions reading; reading is
one way a host uses the license. This host reads each dense source just before
every event it gives, in no place, whoever holds what, and leaves out the
source's other events ([the host](#the-host)). A subscription that samples the
source cannot tell (`samples`, in
[mealy machines and subscriptions](#mealy-machines-and-subscriptions)), so it is
given what the definition gives it
([what the formalization is owed](#what-the-formalization-is-owed), 7). One
that could tell, as `Each(Time)`, is refused as it is held, on a host that reads
that source.

## Mealy machines and subscriptions

A mealy machine (`Mealy`, in [`tea/core/machine.py`][machine]) is a state and a step.
At each event, `step(event)` gives the machine at its next state, and the
messages it gives its holder. It has no view and holds no subscriptions. Its
step is pure and total, as a program's functions are ([a program](#a-program)).

A subscription (`Subscription`, in the same file) says what its holder is
given: what its machine gives. It is a mealy machine at its first state, with
one more thing, `sources`: the sources it asks its host to give it, which the
pump names to the host in `Hold`. A program's run steps its machine at every
event the pump takes while the subscription is held; at an event of none of its
sources, the machine gives nothing and keeps its state. So stepping it at its
sources' events alone would give the same: tested of a subscription in places
by `it_gives_the_same_at_its_sources_events_alone` in
[`tea/core/par_test.py`][par-test].

A subscription also says which of its sources it samples, `samples`: of the
events of each, its machine gives the same if it is given only the latest
before each other event. So it cannot tell that a host left the rest out
([events and sources](#events-and-sources)). One of an author's own samples
none unless it says so, and nothing checks that what it says is true.

There are two:

- `Each(source)` (in [`tea/core/machine.py`][machine]): each event of the class
  `source`. Its machine is the identity: at each event of the class it gives
  that event, and at any other, placed ones among them, it gives nothing.
- `Sampled(source, at)` (in [`tea/core/sampling.py`][sampling]): the latest event
  of the class `source`, its reading, read at each event of the class `at`,
  given as `Sample(reading, event)`. Its sources are `source` and `at`. Its
  machine keeps each reading as the latest; at any other event of the class
  `at` it gives the latest reading, taken at that event. So it is never taken
  at a reading of `source`. Until it has seen a reading it gives nothing. It
  samples `source`, and `Each` samples nothing.

Of `object` every value is an instance, a placed one too. So `Each(object)`
gives a placed event as it is, and a `Sampled` naming `object` keeps or is taken
at one: the one class of which a placed event is an event in no place. Placed
events reach a subscription only where a row's parts are held by hand, or the
world addresses a part; it is not refused, as a catch-all is useful elsewhere.
On a host that reads a dense source, though, `Each(object)` is refused as it is
held, as `Each(Time)` is: it is given every event, the source's among them.

A subscription is a value, and so is each message its machine gives: two equal
subscriptions are one subscription. A subscription of an author's own class
that is no value, as a plain class compared by identity, or a dataclass not
frozen, is refused as a call gives it (`Output`, in [`tea/core/loop.py`][loop];
`it_refuses_a_subscription_that_is_no_value` in [`tea/core/run_test.py`][run-test]):
the run keys each machine by its subscription, so one compared by identity
would start again at every call. A message that is no value, as a list, is
refused as its subscription's machine gives it, naming the subscription (`Run`,
in [`tea/core/run.py`][run];
`it_refuses_a_message_that_is_no_value_naming_its_subscription` in
[`tea/core/run_test.py`][run-test]): the run gives each message once, by its key
(`it_gives_each_message_once_telling_classes_apart`). The types cannot say it: a bound on what a message is would bound
every tea machine's messages, a part's too, and still pass a frozen dataclass
that holds a list.

## A program

A program is a tea machine: `Machine`, in [`tea/core/machine.py`][machine], a mealy
machine with a view and subscriptions. It is a frozen dataclass that implements
four functions, each pure and total:

- `init()`: its first state. It causes nothing.
- `update(state, message)`: a `Next`, which is the next state and the events it
  causes, in order.
- `view(state)`: what it shows, to whoever reads it.
- `subscriptions(state)`: the subscriptions it holds, which give it its
  messages.

Total means total on what a function supports. A bound its types cannot carry,
it asserts: handed anything else, it raises `AssertionError`, and
[the pump](#the-pump) says what follows. A bound its types could carry is a
defect of its typing, not an assertion to make.

What a program holds and what it shows are functions of its state. The pump
causes `Show(view)` when the view changes, and `Hold(sources)` when the sources
the subscriptions name do ([the pump](#the-pump), rule 3).

What a program causes only causes. If it has a result, the result is one more
event, which a host gives as any other; the program is given it only if a
subscription it holds gives it. The asker causes `Double(n)`, and its host gives
`Doubled(n, 2 * n)`, which the asker holds `Each(Doubled)` for.

Starting is an event. A program that does something at the start holds
`Each(Started)`, and does it when given `Started`.

Every message a program is given, a subscription it holds gave: its run gives
it a message only while a subscription that gave it is held
([the pump](#the-pump), rule 2).

A program is written with what [`tea/tea.py`][tea] re-exports, and names the
library only through it: `from tea import tea`, then `tea.Machine`.

## Composition

A part with state is a tea machine of its own. `MachineParallel(p0, ..., pn)`,
in [`tea/core/par.py`][par], is a row of them side by side, as one tea machine;
`MachinePair(first, second)` is the row of two. A part has no name: it is told
apart by its place, its index in the row, and what is in a place is a value
placed, `Placed(i, value)`. Whole:

- Its state is `(s0, ..., sn)`, the parts'; `init()` is the row of theirs.
- `update(s, Placed(i, m))` is `pi.update(si, m)`, each cause `Placed(i, c)`.
- `view(s)` is `(Placed(0, p0.view(s0)), ..., Placed(n, pn.view(sn)))`.
- It holds each part's subscriptions `s`, in order, as `InPlace(i, s)`.
- `InPlace(i, s)`'s machine steps `s`'s at each event at `i`, as the value
  placed, and at each event in no place; it gives what that gives, placed.

So an event in no place, as every reading is, is given to each part that holds
it, once for each, in its place; and an event in a place only to the part there,
as the world addresses one part by giving `Placed(0, Tick(1))`. Places nest: in
`MachinePair(a, MachinePair(b, c))`, `b` is given `m` where the whole is given
`Placed(1, Placed(0, m))`; in `MachineParallel(a, b, c)`, `Placed(1, m)`.

For a row of two or three, of any parts, the checker knows each place by its
index (`Placed[Literal[0], M0] | Placed[Literal[1], M1]`), and refuses a message
at another index, an `int` or a `bool`, or of another part's type; for a longer
row it knows only that a place is an `int`, and only of parts of one type
(`DescribeTheTypeOfARow` and `tea/core/test_par_refused.py`, checked by
[`tea/core/par_test.py`][par-test]). What it cannot say the run asserts: a place is
an `int` from 0, not a `bool` (`DescribePlaced` in
[`tea/core/machine_test.py`][machine-test]), and a part's index; a state has one for
each part (`DescribeWhatTheRunOfARowAsserts` in [`tea/core/par_test.py`][par-test]).
An event the world gives past the row's end is held by no part, and dropped, as
any event no subscription gives.

Performing commutes with placing, and so does showing. A performer of a class of
cause performs it in any place, as the cause placed, and gives what follows in
the same place: following `Placed(0, Double(5))`, the doubler gives
`Placed(0, Doubled(5, 10))`. Whoever shows `Placed(0, v)`, alone or within a
view, shows `v` and gives what follows it in the same place: a click of the
first's "+" in `MachinePair(Counter(), Counter())` is given as
`Placed(0, Increment())`. One rule does both, `Placed.within(give)` (in
[`tea/core/machine.py`][machine]): what the place holds, and `give` in that place. So
what follows a part's output reaches each part beneath the output's place that
holds its class. A part's own outputs, what it causes and what it shows, are in
its own place, so each part is given what follows its own outputs and no part's
beside it; and, where no parent above it causes events of its own, nothing that
follows any output but its own. A parent written by hand that holds a row and
causes events itself causes them at its own level, so each part beneath it that
holds their class is given what follows them (found by the kernel session,
[`tea-run.md`][tea-run]). A parent whose results are its own alone is itself a
part: `MachineParallel(own, a, b)`.

That performing commutes with placing is asked of the program's performer. A
`Performer` (in [`tea/host/hosting.py`][host]) keeps it of modules that each give what
follows a cause through the `give` handed with that cause: it performs a placed
cause as the cause it places, and places what is given through that `give`. A
module that keeps one `give` and gives a later cause's results through it gives
them in the first cause's place
(`it_places_what_a_module_gives_by_the_give_it_gives_through` in
[`tea/host/hosting_test.py`][host-test]); a sync module cannot. Nothing checks it. So a
host's author writes nothing for places, and the type of a performer says what
it performs: a `Performer[C]` performs `Anywhere[C]`, `C` in places at any
depth. The checker compares that with what a program causes
([the host](#the-host)), so it refuses a host that leaves a part's cause
unperformed; a performer of a place class, which it would take for one of a
part's causes, is refused as it is made
(`it_refuses_a_place_class_as_it_performs_in_any_place` in
[`tea/host/hosting_test.py`][host-test]). Another binding's host keeps the same rule. Of the world's
performer something else is asked: its readings are in no place, as reading
lazily needs ([what the formalization is owed](#what-the-formalization-is-owed),
1). The host asserts it of each reading (`it_refuses_a_reading_in_a_place` in
[`tea/host/hosting_test.py`][host-test]).

That showing commutes with placing is asked of the arena, whose modules of
`Show` draw a view and give what its inputs name. The types take it to the
place: a part's view is reached only through it, as `Placed[Literal[0], V]` is
not `V`. Past that, nothing checks it. An arena gives what follows a placed view
through `within`, at each place it passes on the way to the input:

    (_, _, plus), give = first.within(host.give)
    give(plus.clicked)

An arena that unwraps a place by `.value` and gives what the view names gives it
in no place, to every part that holds its class, silently
(`it_counts_it_in_both_if_the_arena_unwraps_by_value_unchecked` in
[`python/counter_test.py`][counter-test]). `.value` is for a reader that gives
nothing, and a parent that drops a place on purpose. An event in no place, as
the world gives a key, still reaches each part that holds it.

Two tea machines of the same message, view and cause types are equivalent, `≈`,
when at their first states they hold equal subscriptions and show equal views,
and, given any list of messages from their first states, each call of `step`
gives an equal `Output`, equal as [values](#events-and-sources) are. Their
states may differ. The
congruence: if each `pi ≈ pi'`, then
`MachineParallel(p0, ..., pn) ≈ MachineParallel(p0', ..., pn')`. A part may be
replaced by an equivalent one with no change to its parent's code, nor to its
records: what is equal is written the same ([the wire](#the-wire)).

The law of rows is flattening: a row that holds a row at index `k` is the row of
all the parts, `Placed(k, Placed(i, x))` becoming `Placed(k + i, x)` and each
later index moving up by the inner row's length less one. So a tree of pairs is
a row, its places renamed: `MachinePair(a, MachinePair(b, c))` is
`MachineParallel(a, b, c)`, its `Placed(1, Placed(i, x))` the row's
`Placed(1 + i, x)`, a subscription `InPlace(1, InPlace(i, s))` the row's
`InPlace(1 + i, s)`, and the inner row's view spliced into the outer's. The
renaming is one way: the tree takes an event no event of the row becomes,
`Placed(1, m)` with `m` in no place, which reaches both `b` and `c`. The Python
shows it of one script: a row of three askers and a pair of pairs of the same
three record the same, once renamed (`DescribeARowOfThreeBesideAPairOfPairs` in
[`python/ask_test.py`][ask-test]). The Lean proves that a row of a first part
and the rest is the pair of that part and the row of the rest (`row_succ`), that
a row of one is its part (`row_one`), and the congruence, from the pair's, by
induction (`row_congr`): in the kernel's build,
[`Tea/RowLaws.lean`][row-check]. Flattening at any index is those
two composed by hand.

A parent of a row is defined from the row: `Parent(row, holds=h, handed=f,
shows=g)`, in [`tea/derived/parent.py`][parent], holds the row behind messages
of its own, as the canvas holds its `MachinePair` behind its keymap. Its author
gives `h`, the subscriptions it holds of its own, and two functions:
`f(m)`, the placed messages the row is handed of its own message `m`; and
`g(views)`, its view of the row's. Its state is the row's, and `init()` the
row's. Whole:

- It holds `h`, then what the row holds.
- `update(s, m)` of its own message `m` is the row's `update` folded over `f(m)`
  from `s`, each cause joined in order; of a placed message, the row's `update`.
- `view(s)` is `g` of the row's `view(s)`.

It adds no law: it is a tea machine written with the row's functions alone, so
the Python keeps it above the core, and a binding needs it only to write the
canvas the same way. Its own messages are in no place, and nothing checks it:
one in a place is handed to the row. It is tentative: the canvas is its one
user, and a second parent that it serves, or fails to, settles it.

A parent may also hold parts by hand. The law reaches through it
only if the parent hands a part's state to that part's four functions
alone and reads nothing else of the part: the canvas looks a key up in bindings
of its own, not its help's. Such a parent must hold what its parts hold, and
hand each what that gives; nothing checks one written by hand. A `Parent`
keeps all three by construction: what it holds of its own is fixed, and `f`
and `g` are given nothing of the row's state, so the law reaches through it
(found by the kernel session, of an `h` that was given the state, and proved
by it: `Tea.parent_congr`, in the kernel's build, [`Tea/Parent.lean`][parent-lean]). Either must also show each part's view in that part's
place, or hand the part what follows that view itself. The checker refuses a view of its own
that forgets a place (`it_is_refused_by_the_checker_forgetting_a_place` in
[`python/counter_test.py`][counter-test]), but not one that drops it by
`.value`, as the canvas drops both its parts', whose views name no input. A
parent that drops a part's place says that what the view names is its own or the
world's: a "?" on the help's screen pressed as the key is, which the canvas's
keymap reads (`it_opens_the_help_at_a_click_as_the_key_does` in
[`python/canvas_test.py`][canvas-test]).

## The loop

The loop is one deterministic function, `step(program, state, message)`, in
[`tea/core/loop.py`][loop]. Its state is the program's state. It reads no clock,
performs nothing and draws nothing.

It gives the program `message`, by `update`, and gives the next state and an
`Output`: what was caused, and the subscriptions and view at the next state.
Which messages the program is given is the run's to say, not the loop's
([the pump](#the-pump)).

## The pump

The pump is cut where it stops being pure: two mealy machines, each pure, and
the pump, which runs them.

- A run (`Run`, in [`tea/core/run.py`][run]) is a program with the mealy machine of
  each subscription it holds, as one mealy machine over events. Its state is
  the program's with those machines; its step is the program's turn at an
  event (rules 2 and 5); it gives the `Output` of each call of `step` it makes,
  in order. `begin(program)` gives the run at the program's first state, each
  subscription's machine at its first state, and the output of that state,
  which caused nothing. `Running(program)`, in the same file, is the run as a
  tea machine: its state a `Run`, its message an event, and what it causes at
  each the `Output` of each call; it begins as `begin` does, and holds and
  shows what the program holds and shows. So a monitor wraps a run as it wraps
  any machine ([traces](#traces)).
- `Changes` (in [`tea/core/changes.py`][changes]) is a mealy machine over outputs,
  as a subscription's is over events: at each, `Hold(sources)`, that the
  sources the output's subscriptions name run, if they differ as a set from the
  last output's (the others may stop, as no subscription held could tell their
  events were left out: [events and sources](#events-and-sources)); and `Show(view)`, that its view be shown, if it
  differs from the last output's. At the first output, both.
- A pump (`Pump`, in [`tea/host/pump.py`][pump]) holds a run as a tea machine,
  `Running(program)` or a monitor of it, and the state it has reached; a
  first-in-first-out queue of events; the outputs the run gave that it has yet
  to perform; `Changes`; and three functions of its host's: `refuse_unserved`,
  of what an output holds ([the host](#the-host)); `perform`, of what the
  program causes; and `change`, of `Hold` and `Show`. The last two hand each to
  its performer. What follows, its host appends.

A pump wires no source itself. A `Hold` starts and stops sources, and its host
appends what they give, then calls `drain`. Made, a pump begins the run, as
`begin` does, and holds the first state's output, not yet performed; it has
caused nothing. Its first drain performs that output's `Hold` and `Show` (rule 3)
before it takes any event, so its host knows what the program holds before the
program is given anything. Asked to drain while it drains, it does nothing
more: the drain under way takes what was appended. A pump is given events from
one thread: that guard is not a lock.

1. Whatever happens is appended to the queue: an event a source gives, and the
   result of something caused. Appending never steps the run. An event is
   typed `Event`, and appending asserts the rest of its being a value, what
   it holds: tested by
   `it_refuses_an_event_that_is_not_a_value_as_it_is_appended` in
   [`tea/host/pump_test.py`][pump-test].
2. `drain` takes events from the head of the queue, one at a time, until it is
   empty, and steps the run at each. The machine of each subscription the
   program holds steps. The program is given what they give, in order, each
   once, each by `step`: each only if, at its turn, a subscription that gave it
   is still held. A drain need not end: a program that causes something at
   each result it is given keeps the queue from emptying, and nothing bounds
   it.
3. Then, for each call's output in order, its host refuses what the output
   holds that it cannot serve ([the host](#the-host)), and it performs what
   `Changes` gives there: `Hold` when the sources the subscriptions held name change, as a
   set, and `Show` when the view changes. It does so before it performs what
   the call caused (rule 4), so that a cause acts on the world the call's
   output describes: a cause that looks at what is shown sees the view the call
   shows, and a cause that sets off a source the call holds finds it running.
   Tested by
   `it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused` in
   [`tea/host/pump_test.py`][pump-test].
4. Then it performs what that call caused, in order, each once. A result is
   appended (rule 1), so it is given after every event already queued.
5. Once the event's messages are given, the machine of each subscription the
   program held before the event and after each of its calls is kept; each
   other the program holds starts its machine at its first state. So one
   dropped and taken up again starts again, within one event as across two.

Rules 2 and 5 are the run's, tested with no host in
[`tea/core/run_test.py`][run-test]; what rule 3 causes is `Changes`', tested with no
program in [`tea/core/changes_test.py`][changes-test]; rules 1 and 4, and when rule 3
acts, are the pump's.

That is what a subscription means: what its machine gives, stepped at each event
from the turn after it is taken up. So a `Sampled` taken up at a turn has seen
no reading, and gives nothing until its host gives a reading of `source` after
that turn. One taken up at the turn of a reading of its own source has not seen
that reading.

A drain that raises, by any function it calls (a program's, a subscription's
machine's, a performer's), fails the pump. The error goes to whoever had it
drain, and the pump does nothing else: it stops no source, keeps its queue, and
gives the program nothing of it; what a failure calls for is the business of
whoever owns the host, done with events and performers as they are. From then
on the pump takes nothing, and says so: every later drain raises `Failed`,
whose cause is the first error. Its host's every later give raises it too,
before it reads or appends anything. Tested by
`it_takes_nothing_once_a_drain_has_raised_and_says_so` and
`it_has_its_host_read_and_queue_nothing_once_it_has_failed` in
[`tea/host/pump_test.py`][pump-test].

Of each kind of error:

- An `AssertionError` from a function stated to be total, of a bound its types
  cannot carry: it was handed what it does not support. The model has this
  outcome, and the rule above is what follows.
- Any other exception from such a function breaches its totality: a defect, of
  which the spec promises nothing. The pump fails all the same.
- Whatever a performer raises. A performer is not stated to be total, as it
  acts on the world, so its failing is an outcome the model has. A failure its
  program should hear of, it gives as an event instead.

A failed run stands at a whole event: the run is where its last step that
returned left it, and the event under way is not taken again.

- If the program or a subscription's machine raised, the run's step raised: the
  run stands before the event, and nothing the event's calls caused, held or
  showed is performed, though the calls before the one that raised were made.
- If a performer raised, the run stands after the event: the program was given
  all of its messages, and of the outputs of its calls, the one being performed
  and those after it are unperformed, in part or whole.

Tested by `it_fails_at_a_whole_event` in [`tea/host/pump_test.py`][pump-test]. A
monitor has recorded each call that returned, never the one that raised. So a
trace of a run ends at the last event the run kept, and replays without a
divergence, but not to the failure; a monitor of a program, when the program
raised, may have recorded calls of an event the run did not keep.

Of a failure, a binding owes that its pump fails for good and says so, whichever
of the three kinds the error is. Past that its behaviour is its own: where a
failed run stands, what a monitor has recorded of it, and what a host does with
a give whose reader raises outside a drain ([the host](#the-host)) are this
binding's, and another's may differ.

## The host

A host (`Host`, in [`tea/host/hosting.py`][host]) is a pump of a run and modules, and
knows no program: it is handed the run as a tea machine, `Running(program)` or
a monitor of it, so whoever makes the host places the monitor. Every trace runs
on it. How many kinds of module it has follows from what it asks of them: that
each cause be performed, and what follows be given. One kind does both, a
performer (`Performer(cause, perform)`), which performs each cause of the class
`cause`, once, and gives what follows as events, whenever it follows. One cause
asks more, `Read`, as the event its readings are taken for waits on them: that
what follows be given before the performer returns. That is a property of a
performer, not a second kind: a sync performer
(`SyncPerformer(cause, gives)`) is a performer whose events follow at once:
performing a cause, `gives` returns them, so they are given before it returns.
So there is one kind, and one property, which `Read` alone needs.
Performers add: `p + q` is the modules of both, in order, a performer of what
either performs.

A host is handed two performers, and hands each only its own: the program's, of
what the program causes (the asker's are `ASKER_PERFORMER`, in
[`python/traces.py`][traces]); and the world's, of what the pump causes, `Hold`
and `Show`. Each performs a cause by each of its modules of a class the cause is
of, in order. The world's modules of `Hold` run the sources; those of `Show`
draw. So each module is whole alone: a source is a module of the world's of
`Hold`, which starts and stops it, and, if it is dense, a sync module of `Read`;
two sources are two modules. A module of `Hold` is handed every source held,
`Started` and the results of causes among them, as the pump knows no host's
sources: a source looks among them for each class its events are of, its own or
one above it, as `Each(Tick)` holds a source of `Tock`, a kind of tick. A module
of both a cause and `Hold`, as a bell that rings only while its source runs
(`Bell`, in [`tea/host/pump_test.py`][pump-test]), is handed to both performers: of the cause, to
the program's; of `Hold`, to the world's. A program's cause never reaches the
world's modules, so none of them takes it for the pump's (tested by
`it_hands_the_world_only_what_the_pump_causes` in
[`tea/host/hosting_test.py`][host-test]).

A performer's type names what it performs, in any place
([composition](#composition)). A host is handed each typed by what it uses of
it: the program's as `Performs[...]`, a protocol of `perform` alone, and the
world's as `PerformsAndReads[...]`, which is also asked of `Read`. A performer
meets both by its structure, and its type is taken from its own arguments, not
from where it is made; so the type checker refuses a host whose program's
performer does not perform each class of cause its program causes, or whose
world's does not perform `Hold` and `Show`, the performer made inline too; and
so a program that causes `Hold` or `Show` with no module of its own of it
(`it_is_refused_by_the_checker_a_cause_nobody_performs` in
[`tea/host/hosting_test.py`][host-test], of each call in `tea/host/test_host_refused.py`). A
`Performs` written otherwise than as a `Performer` must keep what is asked of a
performer, that performing commutes with placing; nothing checks that it does.

Whatever the checker passes, a cause no module of a `Performer` performs, the
program's or the world's, is an error that names the cause, as it is caused
(`it_fails_naming_a_cause_no_module_performs` in [`tea/host/hosting_test.py`][host-test]):
a bound the types carry only in part, as a `type[...]` admits a class below the
one it names, whose module performs only some of it.

Every event but a reading passes the host's `give`: the world's, each module's,
whenever it gives, and `Started`, which it gives first. Just before each, it
causes `Read()`, that each dense source be read. That cause alone it does not
perform but asks: of each of the world's sync modules of it, only, as the event
the readings are taken for waits on them, and it gives the readings each
returns, in order. A plain module of `Read` is refused as it is made, as no
host would hand it one
(`it_refuses_to_be_a_plain_performer_of_read_which_is_asked` in
[`tea/host/hosting_test.py`][host-test]); one of a class above it is never handed one.
A host with no dense source has no reading. Then the host has the
pump drain, so what a performer gives after the drain that performed it has
ended is taken at once. The host gives all of it: it drops nothing at arrival,
as what it may leave out ([events and sources](#events-and-sources)) is judged
at an event's turn, and a subscription taken up in between could tell. It
names no source but `Started`, and knows no kind of subscription. Its first give is of `Started`, as it is made: so
the world's modules are handed the first `Hold` and `Show`, and what the program
causes at the start is performed, before the constructor returns. A give is
whole: it reads for each of its events before it appends any. So a sync
performer of `Read` that raises at a give made outside any drain fails nothing,
and gives nothing of that give, not even the events and readings before the one
it raised at: no turn was under way. The error goes to the caller of `give`. So
too an event the pump refuses (rule 1). Tested by
`it_fails_and_queues_nothing_of_a_give_whose_reader_raises_outside_a_drain` in
[`tea/host/hosting_test.py`][host-test].

Each class it has read is a dense source of the host's, every event of which it
leaves out but the readings. So as the pump performs each output, before its
`Hold` and `Show` (rule 3), the host refuses each subscription the output holds
that names a source a dense source's readings are of, at any depth of places,
and does not sample it: an error that names the subscription and the source.
`Each(Time)` is refused so, and `Each(object)`; `Sampled(Time, at=X)` is not.
It is refused as it is held, whatever `Hold` says: taking up `Each(Time)` beside
`Sampled(Time, at=Poke)` changes no source held. A host with no dense source
refuses nothing. Tested by `DescribeWhatAHostCannotServe` in
[`tea/host/hosting_test.py`][host-test].

A test's host has its world's modules ([`tea/host/testing.py`][testing]): of `Hold`
and `Show`, which record what they are handed, and a sync module of `Read`,
which returns a reading of its clock, the script's time. The program's
performer is what the test hands it: `given` hands it the doubler, `DOUBLER`
([`tea/host/fixtures.py`][host-fixtures]).

## Monitors

A monitor (`Monitor(name, machine)`, in [`tea/record/monitor.py`][monitor]) is
`machine`, unchanged, under a name. While its name is monitored
(`monitoring(*names, into=sink)`), each call is written to the sink as a record
of the monitor's name and what the call was handed and gave, but never the
machine's state:

- `Began(monitor)`: `init` was called.
- `Updated(monitor, message, caused)`: `update` was given `message`, and caused
  `caused`.
- `Showed(monitor, view)`: `view` gave `view`.
- `Held(monitor, subscriptions)`: `subscriptions` gave `subscriptions`.

That write is its one side effect; a sink that raises fails the call, as any
function a drain calls does ([the pump](#the-pump)). A record holds no state so
that a machine that behaves the same, its state kept otherwise, is checked by
the same records. Within a run, a name is one monitor's: two monitors of one
name, as in `MachinePair(canvas, canvas)` each monitoring its clock as `clock`,
write
one stream, which replays against neither.

A monitor may wrap any machine, a run, a program or a part: the canvas's
traces monitor its run as `canvas`, and it monitors its clock, inside it, as
`clock`. A part's records are its run as its parent ran it: each message its
parent handed it, and what it caused, showed and held.

## The wire

How a value is written as data, and read back, is [`tea/record/wire.py`][wire]:

    type Data = None | bool | int | str | list[Data] | dict[str, Data]

- `encode` writes `None`, a boolean, an integer and a string as themselves; a
  sequence as a list; a class as a dict of its bare
  name to `null`; and a dataclass instance as a
  dict of its class's name to a dict of its fields. It writes nothing else: a
  float, a dict or a function is an error. So a machine whose records are
  written is given, causes, shows and holds only values made of these. Its
  state is never written, and may be anything.
- `decode` reads that back, building an instance only of a class in the
  vocabulary it is given (`vocabulary(*modules)`: the dataclasses of those
  modules, by bare name), by its constructor given every field: so one with a
  field its constructor does not take (`field(init=False)`) is not read back. A
  list is read as a tuple. A class is read as the class of that name. A
  vocabulary may also name, by index, the vocabulary that what is at each
  place is read in, its part's: `Vocabulary(classes, places=(v0, v1))`. So
  parts whose classes share a bare name, as the asker's and the canvas's
  `View`, share a trace, each read by its place
  (`DescribePartsWhoseClassesShareABareName` in
  [`python/traces_test.py`][traces-test]). A name in no place that the
  vocabulary does not hold is read as the class its places' vocabularies, at
  any depth, read it as, so a part's event that the world gives to the whole
  is read as the part's. Two parts' classes of one name are not told apart in
  no place, as a parent that drops its parts' places shows them: such a name
  is refused, naming both modules (`known_as`, tested in
  [`tea/record/wire_test.py`][wire-test]), and so is a vocabulary of two classes of
  one name, which says what to do.
- Two values are the same (`same`) when they are written the same. So `True` is
  not `1`, and a tuple is a list. Of values the wire writes, `same` holds equal
  what the run does, but two classes of one bare name, which it holds the same;
  and it writes a plain value only of just those classes, so an enum's member,
  which the run tells from its value, is refused
  (`it_agrees_with_the_run_where_the_wire_writes_both` in
  [`tea/record/wire_test.py`][wire-test]). A float it does not write.

> [!@bukzor] 2026-12-08, sensatim (the ledger's PROGRAM_FRACTIONS and
> FLOAT_IN_TRACE): an end-user's program may carry a float, and a ratio of
> whole numbers, and a trace should be able to hold a float; neither is wise,
> and rounding below the precision actually had is recommended. That rules
> what must be possible, not what is built here.

So whole numbers are no rule of a trace. This wire writes no float today, and
a run that carries one is not yet traced: a written form for a float is owed
by nothing, and may be added without changing a trace that holds none. The run
compares a float as it does any value.

A record is a dataclass instance, and is written as any other
(`as_json(record)`, in [`tea/record/trace.py`][trace]), as one JSON object:

    {"Updated": {"monitor": "asker", "message": {"Ask": {"n": 5}}, "caused": [{"Output": {"caused": [{"Double": {"n": 5}}, {"Log": {"n": 5}}], "subscriptions": [{"Each": {"source": {"Started": null}}}, {"Each": {"source": {"Ask": null}}}, {"Each": {"source": {"Doubled": null}}}], "view": {"View": {"total": 0}}}}]}}

So a trace names the classes and fields of what it holds by the Python's own
names: a subscription is `{"Each": {"source": {"Ask": null}}}`. A placed value is
`{"Placed": {"place": 0, "value": {"Ask": {"n": 5}}}}`, a `MachinePair`'s view
`[{"Placed": {"place": 0, "value": ...}}, {"Placed": {"place": 1, "value": ...}}]`,
and a placed subscription names its place by index:
`{"InPlace": {"place": 0, "subscription": {"Each": {"source": {"Ask": null}}}}}`.

## Traces

A trace is a monitor's records, one per line, in call order, as a UTF-8 file of
JSON lines. Those of this spec are at `spec/<program>/traces/*.jsonl`: each the
records of a monitor of a program's run, `Monitor(name, Running(program))`,
while a host with its performers runs it through a script.
[`python/traces.py`][traces] writes them; from `python/`:

    uv run python traces.py

and [`python/traces_test.py`][traces-test] checks that those on disk are what it
writes, and that each replays read back from disk.

A trace is a claim about a run, not about calls one by one: it holds only of a
caller that calls each function on the state the latest `update` gave (or
`init`, before any). A pump is such a caller of a run, a run of its program,
and the canvas of its clock.

A run's trace, made by a pump, records its calls in this order. Once, as the
run begins: `Began`, then `Held` and `Showed` at the program's first state. Then
for each event the run takes, readings included, one `Updated`: the event, and
the `Output` of each call of `step` it made, in order, each what the call
caused and the program's subscriptions and view after it. An event that gives
the program no message is recorded with no output. So one event's batch shows
only by its consequences: the asker given two asks together causes both
doublings before either result is given it. Replay needs only the order of
`Began` and `Updated`, and where each other record falls among them; a binding
that writes conforming traces needs all of it.

A binding is checked by these traces when it implements the run (`Run`,
`Running`), the wire, and replay: replayed against its run, a trace names each
record the run does not reproduce, the first at the event where it goes wrong
([`python/run_trace_test.py`][run-trace-test]: a run that gives an event's
messages out of order; one that does not start again the machine of a
subscription taken up again, which only the traces of `HeldAgain` and
`HeldAgainWithinAnEvent`, in [`tea/core/fixtures.py`][fixtures], show; and one
whose output drops a `Hold`). A
binding's host and pump are not yet checked against anything: no trace records
what a pump performs, or in what order.

## Replaying a trace

`replay(machine, records)`, in [`tea/record/trace.py`][trace], runs `machine` through
the records, with a state of its own: begun at each `Began`, and given each
`Updated`'s message at the state it has reached. At that state it checks each
record, by `same`: an `Updated`'s `caused`, a `Showed`'s view, a `Held`'s
subscriptions. It yields a `Divergence`, the record and the result given
instead, for each that does not match. The records are of one monitor: those of
several, as one sink takes them (`monitoring("outer", "inner", into=...)`),
interleave no one machine's calls, and are refused
(`it_refuses_records_of_two_monitors` in [`tea/record/trace_test.py`][trace-test]).

A divergence changes no state, so `replay` checks every record. Past the first
divergence, though, the records may hold what this machine would not have been
given (the result of a cause it did not cause), so later divergences may follow
from the first.

Replayed alone, a part is checked as a function of what its parent handed it:
the clock, given the canvas's messages, shows and holds what it did. Whether the
parent handed it the right messages is the parent's trace to check.

A trace is read back by `from_json(line, known)`, where `known` is the
vocabulary of the program whose run it records, with `Output`'s module,
`tea/core/loop.py`.

## What the formalization is owed

The Python tests these, and proves none:

1. Thinning, a statement about `Sampled`'s machine alone, or in places at any
   depth. Thin a stream of events for a source `D` and a class `X`: keep every
   event that is not a reading of `D` in no place, and of the readings of `D` in
   no place at least the latest before each event of `X`. Then the machine of
   `Sampled(D, at=X)`, or of it in places, started at its first state at the
   same place in each (at the head, or just after the same event kept in both),
   gives the same messages at the stream as at its thinning. A reading in a
   place counts for nothing in the thinning: none is dropped, as a placed
   `Sampled` may take one for the latest; and none stands for the latest in no
   place, as a `Sampled` in no place does not see it
   (`it_gives_otherwise_if_a_reading_in_a_place_counts_for_the_thinning`). A
   host reads each dense source just before every event it gives, in no place,
   so the latest reading of `D` before an event is the one read for it. So a
   host that read `D` only for the events a held `Sampled` of it is taken at
   would give that `Sampled` the same, if it was held when each such event was
   given: the thinning that licenses reading lazily, which no host does.
   Tested by `it_gives_the_same_at_a_stream_as_at_each_thinning_of_it` in
   [`tea/core/sampling_test.py`][sampling-test]: every stream a host with two dense
   sources gives of up to four events of three classes, `D` each source, `X`
   each of six, every thinning and every start. Those streams hold no event in
   a place; the statement with places is derived by hand (the kernel session,
   [`tea-thinning.md`][tea-thinning]).
2. A monitor changes nothing: for every function and arguments,
   `Monitor(name, machine)` gives what `machine` gives, monitored or not, of a
   sink that returns; and its records hold no state. `Monitor` is written so.
   Tested of the run of one program, which causes and changes what it holds,
   by `it_gives_what_its_machine_gives_monitored_or_not` in
   [`tea/record/monitor_test.py`][monitor-test].
3. A trace replays: the records a monitor makes of a machine, run by a caller
   that calls each function on the latest state, replayed against that machine,
   give no divergence, and the same once written and read back. So do they
   against any machine that, from its first state, given the same messages,
   causes, shows and holds the same, however it keeps its state. Tested in
   [`tea/record/trace_test.py`][trace-test] (the second against `Tally`, which keeps
   each tick where the machine recorded keeps a count),
   [`python/canvas_test.py`][canvas-test] and
   [`python/traces_test.py`][traces-test].
4. A pump's pure part is the run and `Changes`. The run of a program is a mealy
   machine over events whose output at each is a list of `Output`s. At one
   tick per event it is no kernel combinator around the program, as an event
   may give the program any number of messages. At one tick per call it is the
   program in delayed feedback with its subscriptions' machines: what the
   program holds after one call decides whether it is given the next message,
   and the run's step at an event is that machine stepped until the event's
   messages are handed over (derived by hand, not checked). It is no fixed
   parallel composition, as the set of machines changes with the program's
   state. What a pump performs, in order, is what `Changes` gives at each
   output followed by what that output's call caused, for the first state's
   output (`begin`'s) and then each output of the run; the pump adds only the
   queue, re-entry and failure. The congruence is proved, not owed: with `≈`
   as in [composition](#composition), if `a ≈ a'` then `begin` gives equal
   first outputs of both, and their runs equal outputs at every list of
   events, as a run touches a program only through its four functions, if
   nothing tells apart what is equal, a subscription's machine
   included, as 5 needs of a parent. The
   kernel session proves it, inherited: a run is a kernel term around the
   program, and that term's congruence is the kernel's (`Tea.Run_congr`, in
   the kernel's build, [`Tea/RunLaws.lean`][run-laws]; the note is
   [`tea-run.md`][tea-run]). [`tea/core/run_test.py`][run-test] pins the run's step.
5. The congruence of rows ([composition](#composition)) is inherited, not
   owed: with `≈` as defined there, the kernel's with the run's equality taken
   for equality of outputs, [`tea-par.md`][tea-par] shows the pair, given one more input
   that changes nothing, equal to the kernel's
   `arr route ⟫ (lift a ∥ lift b) ⟫ arr merge`, and the pair's congruence
   follows from `par_congr` and `seq_congr`; the row's follows from the pair's
   by induction (`row_congr`, [`Tea/RowLaws.lean`][row-check]),
   each checked by Lean in the kernel's build. A parent must not
   tell apart what is equal, as one written by hand that tells a tuple from a
   list of the same items breaks the law. `InPlace`'s machine is a pure function, the lifted
   machine of the subscription placed, and a pure wrap, so a placed subscription
   is equivalent whenever the one inside is; its function hands an event in no
   place to the inner machine as itself, an event in its place as the value
   placed, and an event in another place as none. What rests on performing and
   showing commuting with placing, and not on the kernel: that each part is
   given nothing that follows the outputs of a part beside it. Tested of causes,
   with two askers and three nested, in [`python/ask_test.py`][ask-test]; of
   views, with two counters, three nested, and a parent that lays two out, in
   [`python/counter_test.py`][counter-test].
6. The run of a row is its parts' runs side by side. At each event, the run of
   `MachineParallel(p0, ..., pn)` gives the outputs of `p0`'s run stepped at
   its share of the event, then those of `p1`'s, and so on: a part's share of
   an event in no place is the event, of one at its index the value placed,
   and of one at another index nothing. Each output is what its call caused,
   at its part's place, and every part's latest subscriptions and views,
   placed. So a part takes its turn in a row as it would alone, and is given
   what its own subscriptions give of the events in no place and those at its
   place. Stated by the kernel session ([`tea-run.md`][tea-run]) of the pair;
   unproven. Tested by
   `it_is_its_parts_runs_side_by_side` in [`tea/core/par_test.py`][par-test]: rows
   of two and three, lists of events up to two places deep, at parts that
   cause, hold a subscription twice, take one up and drop one within an event,
   and nest.
7. A fast implementation gives what the definition gives
   ([events and sources](#events-and-sources)). Let `xs` be a stream of
   events with events of a dense source `D` in no place among them: as `D` is
   dense, one comes before the first other event and between each two. Let
   `ys` be the stream a host that reads `D` gives of it: each event of `xs`
   not of `D`, in order, each just after the latest event of `D` before it in
   `xs`. Then the machine of a subscription that names no class `D`'s events
   are of, or of `Sampled(D, at=X)` for any `X`, started at its first state
   just after the same event of both streams, or at their heads, gives the
   same messages at `ys` as at `xs`. It follows from 1, as `ys` repeats no
   reading and so thins `xs` for `D` and every `X`, and from a machine's
   giving nothing and keeping its state at an event of none of its sources;
   the Python tests each of those, not this. `Each(D)`'s machine gives the
   same only where `ys` is `xs`: it differs wherever the host leaves a reading
   out, as where two come with no other event between (`D1, D2, A` is given as
   `D2, A`). Of a stream with
   two other events and no event of `D` between them, which is no stream of a
   dense source, the law is not claimed: there a host's reading repeats, and a
   `Sampled` started between the two tells (the kernel session's
   counterexample, `1, 4, 4`).

[python]: ../python/README.md
[ask]: ask/README.md
[canvas]: canvas/README.md
[machine]: ../python/tea/core/machine.py
[machine-test]: ../python/tea/core/machine_test.py
[host]: ../python/tea/host/hosting.py
[test-host-refused]: ../python/tea/host/test_host_refused.py
[host-test]: ../python/tea/host/hosting_test.py
[clock]: ../python/tea/core/clock.py
[started]: ../python/tea/core/started.py
[browser]: ../python/tea/browser.py
[sampling]: ../python/tea/core/sampling.py
[tea]: ../python/tea/tea.py
[loop]: ../python/tea/core/loop.py
[par]: ../python/tea/core/par.py
[par-test]: ../python/tea/core/par_test.py
[parent]: ../python/tea/derived/parent.py
[ask-test]: ../python/ask_test.py
[pump]: ../python/tea/host/pump.py
[run]: ../python/tea/core/run.py
[run-test]: ../python/tea/core/run_test.py
[changes]: ../python/tea/core/changes.py
[changes-test]: ../python/tea/core/changes_test.py
[monitor]: ../python/tea/record/monitor.py
[monitor-test]: ../python/tea/record/monitor_test.py
[trace]: ../python/tea/record/trace.py
[trace-test]: ../python/tea/record/trace_test.py
[testing]: ../python/tea/host/testing.py
[pump-test]: ../python/tea/host/pump_test.py
[fixtures]: ../python/tea/core/fixtures.py
[host-fixtures]: ../python/tea/host/fixtures.py
[sampling-test]: ../python/tea/core/sampling_test.py
[wire]: ../python/tea/record/wire.py
[traces]: ../python/traces.py
[traces-test]: ../python/traces_test.py
[run-trace-test]: ../python/run_trace_test.py
[wire-test]: ../python/tea/record/wire_test.py
[canvas-test]: ../python/canvas_test.py
[counter-test]: ../python/counter_test.py
[tea-par]: ../docs/dev/mealy-kernel/docs/tea-par.md
[row-check]: ../docs/dev/mealy-kernel/Tea/RowLaws.lean
[parent-lean]: ../docs/dev/mealy-kernel/Tea/Parent.lean
[run-laws]: ../docs/dev/mealy-kernel/Tea/RunLaws.lean
[tea-run]: ../docs/dev/mealy-kernel/docs/tea-run.md
[tea-thinning]: ../docs/dev/mealy-kernel/docs/tea-thinning.md
