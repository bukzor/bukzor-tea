# Which of composition's premises would hold by construction if a place were a type?

> [!DRAFT] agent-authored 2026-12-07 by the kernel session, vetoable. An answer
> to
> `63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-017-which-premises-hold-if-a-place-is-a-type.md`.
> It follows `tea-thinning.md`.

A place cannot affordably be a type in Python. It can stop being a value: hold
whom an event is for beside the event, and never wrap an event. A sketch of that
passes every check with `ask.py` and `canvas.py` unchanged and the traces
byte-identical. It makes one law unconditional and removes one assertion and one
definition. It does less than was predicted, costs 34 lines net, and leaves four
premises that are the price of Python.

Read: `/python/` and `/spec/` at `51211c0`. The sketch was built by a sub-agent
(`../subagents.kb/2026-12-07-006-place-beside-the-event-sketched.md`) in a
scratch copy; its tests were rerun by the kernel session (72 pass). Its diff is
`tea-places.sketch.patch`, beside this note.

## 1. Unit 048 as landed

Nothing found false in its sentences about the laws.

- **An arena may give a placed event.** The thinning needs nothing of events
  that are not readings, so asking only that readings be in no place is enough.
- **"A source is never a place class", unchecked.** True as a rule. Whether it
  is worth an assertion is answered by 3: the rule exists only because a place
  is a value among the events.

## 2. What composition rests on that nothing checks

| Premise                                                                              | In the kernel                                                                                                    | Why it is a premise in the Python                                                     |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| A module gives what follows a cause through the `give` handed with it                | No host. Results that return to their part are `par` of the parts' own feedback (`Machine.par`, `Machine.loopD`) | One performer serves every place, and the place rides in a callback a module may keep |
| A `Performs` written by hand commutes with placing                                   | The same                                                                                                         | The checker compares a `Performer` by name only, so the host takes a protocol         |
| A parent hands a part's state to that part's functions alone                         | By construction: a combinator cannot see `Machine.State` (`seq_congr`, `par_congr`, `loopD_congr`)               | A parent is a class that holds the part and its state as values                       |
| A parent holds what its parts hold, and hands each what that gives                   | By construction: wiring is by types                                                                              | Subscriptions are lists joined by hand                                                |
| A parent does not tell apart what `==` holds equal                                   | Equality is identity                                                                                             | `True == 1`; no built-in equality is both strict and structural                       |
| No parent above a part causes events of its own (a condition)                        | No "event for everyone": sharing is an explicit copy                                                             | An event in no place is handed to everything beneath                                  |
| A source is never a place class                                                      | A place is a type constructor, not a value                                                                       | `First` is a class among the events' classes                                          |
| At an event of none of its sources, a subscription gives nothing and keeps its state | A machine's input type is all it can be given                                                                    | Every machine is stepped at every event, an `object`                                  |
| Functions are pure and total; events are values                                      | By construction                                                                                                  | Python; the second is asserted as an event is queued                                  |

## 3. The least form: the place beside the event

**A place as a type is not affordable.** The kernel's form, written out, gives
every machine a type for the world's events it takes and one for the results of
its causes, beside the four it has, and gives every cause the type of its
result. The second is what unit 002 removed because the owner could not read it.
No author would rather write it.

**What is affordable: an event is never wrapped.** Whom it is for is an address
held beside it in the queue: a tuple of places, or none, meaning everyone. The
run steps a held subscription's machine only at an event for everyone or for
exactly its address. `Par`, and `First` and `Second` in messages and causes, are
as they are. Signatures, from the sketch:

```python
type Address = tuple[type[Placed], ...]      # (Second, First); () is a program's own level
def address(subscription) -> Address: ...     # of InPlace(place, s): (place, *address(s))
class Run: def step(self, event, to: Address | None = None): ...
class Give(Protocol): def __call__(self, event, /, *, to: Address | None = ...): ...
host.give(KeyDown("r"), to=(First,))          # an arena addresses a part
```

What the authors of `canvas.py` and `ask.py` write: exactly what they write now.
Neither file changes, and all four traces are byte-identical.

**What the sketch showed, against what was predicted:**

- **Holds with no rule: a parent's results are its own.** A parent that causes
  `Double(n)` and holds two askers is alone given its `Doubled`; the askers stay
  at 0, where today they total 24 (`it_alone_is_given_what_follows_its_cause`).
  So "each part is given what follows its own causes, and nothing that follows
  another's" needs no condition.
- **Gone: the assertion that a reading is in no place.** A reading is given for
  everyone, and cannot be given otherwise.
- **Gone: "an event of a source, in places at any depth"**, and `Placing`'s
  unwrapping. An event of a source is an instance of it.
- **Only partly: a source that is a place class.** No event a host or a
  performer makes is a `First`. But `host.give(First(Tick(1)))` is still
  accepted, and `Each(First)` gives it. Closing that takes a refusal where an
  event is queued.
- **Not as predicted: thinning.** The plain rule is still false when a reading
  is addressed to one part: `time(3)` for everyone, `time(9)` for the first,
  `Tick(1)` thins to drop `time(3)`, and a `Sampled` elsewhere loses its sample.
  The rule holds where every reading is for everyone, which is now so by
  construction of the host and not by an assertion (500 generated streams). So
  the lemma keeps a qualifier, with a different wording.

**A second step, six lines: step a machine only at its sources' events.** The
premise "at an event of none of its sources it gives nothing and keeps its
state" then cannot be broken, since the machine is never stepped there, and
reading lazily is the meaning and not a licence. A subscription that names its
sources wrongly starves in every test, not only on a host that thins. No test
changed.

**What it costs:**

- 85 lines added and 51 removed outside tests, over `host.py`, `par.py`,
  `pump.py` and `run.py`: 34 more, on a day the measure already rose.
- `run.py` learns of places; today only `par.py` and `Performer` know them.
- A `give` takes an optional address, so it is a `def` and no longer a lambda,
  and the host tells "the program's own level" from "everyone".
- An event for a whole subtree cannot be said: an address is exact.
- Python's checkers cannot state any of it. An address is a run-time tuple; the
  types say only what they say today.

## 4. The price of composing in Python at all

These stay premises in any form found:

- **A module gives through the `give` handed with the cause.** It is better read
  as a definition: what follows a cause is what its module gives through that
  `give`. Then placing holds by construction, and a module that keeps a `give`
  is a wrong module, as a doubler that triples is.
- **The two rules on a parent written by hand.** They hold by construction only
  if the parent is an operator and not a class: the kernel's `seq` in tea form,
  where what the first causes is handed to the second. The canvas's keymap would
  become a machine with no state and three empty functions, its messages would
  nest one deeper and its traces would change. For one canvas that is a worse
  trade than two sentences.
- **`==`.** Python has no equality that is strict and structural. Since
  `8329ddb` the run has its own, `key` (`/python/tea/core/machine.py`).
- **Purity, totality, values.** Python.

## Recommendation

Take the second step now: it is six lines and retires a premise every
subscription carries. Take the first when the Python next settles, before the
TypeScript and the Lean are ported to it: each of the last three rounds of
faults came from an event wrapped in a place, and each binding will otherwise
carry the wrapping's sentences. The kernel session's bias is toward its own
forms, and the count is 34 lines more: the Python's session should weigh it by
whether a host's author would rather write `give(event, to=...)`.
