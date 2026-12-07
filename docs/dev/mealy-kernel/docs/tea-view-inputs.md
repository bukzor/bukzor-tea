# Is an input that a part's view names given to its part?

> [!DRAFT] agent-authored 2026-12-07 by the kernel session, vetoable. An answer
> to
> `/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-021-is-an-input-a-view-names-given-to-its-part.md`.
> It follows `tea-places.md`.

Not today. The view is the one output of a part that `Par` does not place, so
nothing can be asked of whoever shows it. Place it, `(First(v1), Second(v2))`,
and the law is the one the spec has, read one level deeper. Written blind to the
Python's session's answer (`/trash/058/` and its plan above 057 were not
opened).

Read: `/python/` and `/spec/` at `e8592fd`. The four forms were sketched by a
sub-agent (`../subagents.kb/2026-12-07-007-view-inputs-placed-four-ways.md`) in
`/trash/bridge-021/`; its tests were rerun by the kernel session (92 and 2
expected failures, 94, 94, 100 pass on its four branches) and its diff of form B
read. The Lean is `tea-view-inputs.Check.lean`, beside this note, checked by
Lean 4.36.0 and outside the build.

## 1. The law that is missing

**What `Par` does to each of a part's four outputs:**

- Causes: placed, `First(c)`.
- Subscriptions: placed, `InPlace(First, s)`.
- State: paired, and nobody outside reads it.
- View: paired, `(v1, v2)`, and the host reads it. No place is in it.

"Performing commutes with placing" says: perform `First(c)` as `c`, and give
what follows as `First(e)`. It cannot be asked of whoever performs
`Show((v1, v2))`, because that cause holds no place to commute with. The
performer is handed a pair, and a pair is also what a single part may show: the
counter's own view is a tuple of three.

**The law, in the spec's words:**

> What follows a part's outputs is given in that part's place. Its outputs are
> what it causes and what it shows. So `Par` shows each part's view in its
> place, and whoever shows `First(v)`, alone or within a view, shows `v` and
> gives what follows it as `First(e)`.

It is the same law, not a second one, with two changes of wording:

- "A part's own causes" becomes "a part's own outputs".
- A place may be inside a cause, not only around it. `First(Double(5))` has its
  place outermost, and the library's `Performer` handles that for every module.
  `Show(Board(First(v1), Second(v2)))` has its places within, where only the
  module that walks the view meets them.

What a part holds is the exception, and stays one: a source's events are the
world's, in no place, and every part that holds the source is given them. A
click is not that. It follows what one part showed.

In the kernel's terms, the law says the world of a pair is the pair of the
parts' worlds: the drawer of the whole behaves as a drawer for each part, side
by side, with the same routing before and merging after that `tea-par.md` gives
`Par` itself.

## 2. Why the kernel cannot have the fault

Two facts, both by construction:

- **No input is for everyone.** `Machine.par` (`Mealy/Machine.lean`) hands the
  first part the first half of its input and nothing else. To reach both parts
  an input must be copied by a wire someone wrote. The Python's rule "an event
  in no place reaches every part that holds it" is that copy, made by default.
  It is row 6 of the table in `tea-places.md`, found a second time.
- **A part's input is not an input of the pair.** The pair's message type is
  "the first's or the second's" (`TeaM.par` in `tea-par.md`'s appendix:
  `M1 ⊕ M2`). If a view names messages, the pair's view must name the pair's
  messages, so each part's view has to be renamed or the definition does not
  type-check. `TeaV.par` in the check file is that definition: delete the
  renaming and Lean refuses it. In Python the same mistake type-checks, because
  a host takes any event.

The theorem `click_first` in the check file states what follows: a click in the
first part's view steps the first part as it would alone and leaves the second
where it was. Its one premise is about whoever shows the view and clicks:
renaming the inputs a view names renames what is given, and changes nothing
else. In plain words: **a drawer gives only what the view names, as named.**
That premise is the least any form can ask, and the forms below differ in how
close they come to it.

## The four forms

Each was sketched and clicked in four programs: two counters; three, nested; a
parent written by hand that shows its two counters swapped inside a view of its
own, as the canvas lays out its parts; and one machine alone whose own view is a
pair of buttons. Wanted: only the part clicked counts.

**A. The host places by position in the pair's view.**

- Shown: right for two and for three. Wrong for the parent (both count) and for
  the machine alone (its click is given as `Second(Increment())` and lost).
- By construction: nothing.
- Premise: the drawer knows which pairs in a view a `Par` made. Nothing in the
  view says, so no drawer can keep it.
- Cost: no line in `tea/`, no trace changes.

**B. `Par` gives each part's view in its place.**

- Shown: right in all four.
- By construction: a part's view cannot be reached except through its place. The
  view's type says so, `tuple[First[V1], Second[V2]]`, which is exact.
- Premises: the drawer wraps what it gives in each place it passed, outermost
  last; and a parent written by hand that lays out a part's view keeps the
  wrapper around it. A drawer that forgets gives the event to every part, with
  no error.
- Cost: `tea/par.py` 6 lines added and 3 removed. `counter.py` and `ask.py`
  unchanged. `canvas.py` changes one line, to unwrap its parts' views, which
  name no input. Two traces change in their views only:
  `ask/traces/two-side-by-side.jsonl` (11 of 33 lines) and
  `counter-and-book/traces/clicked-up-up-down.jsonl` (6 of 18). The canvas's
  traces do not.

**C. The view is mapped, as Elm's is.** Python cannot tell an event a view names
from any other value in it, so the author marks each:
`Button("+", Input(Increment()))`. `Par.view` walks each part's view and
replaces `Input(e)` by `Input(First(e))`.

- Shown: right in all four.
- By construction: the place reaches the drawer inside what it gives, through
  any parent and any layout. The drawer knows no place.
- Premises: the drawer gives only what an `Input` holds, which is exactly the
  premise of `click_first`; and every event a view names is marked. An unmarked
  one is in no place, with no error.
- Cost: 55 lines added and 5 removed over `tea/par.py`, a new `tea/input.py`,
  `tea/tea.py` and `counter.py`. Every view is walked whole at every call. The
  types cannot state it: `Par.view` needs a `cast`, as Python has no type for
  "this view, naming other messages". One trace changes (`counter-and-book`, 6
  of 18 lines).

**D. The place beside the event, the address the view's to name.** A part does
not know its address, so the `Par` must still add it to the view: D is B, with
the drawer giving `give(event, to=(First,))` in place of `First(event)`.

- Shown: right in all four, on the sketch of `tea-places.md`.
- It adds nothing to B for this question, and one trap: an address of `()`
  reaches no part and none reaches both.
- Its other effects are those of `tea-places.md`. The sketch's other tests were
  not brought up to date (18 fail), so nothing else is claimed of it.

**On the table of nine in `tea-places.md`:**

- None of the forms removes a row. The cause is row 6, an event for everyone,
  and all four leave it.
- A adds a row no drawer can keep.
- B adds one row, kin to rows 1 and 2: whoever shows a placed view gives what
  follows in its place. It widens row 4: a parent shows its parts' views in
  their places.
- C adds two rows: a drawer gives only what is marked, and every input is
  marked. It adds nothing to row 4.
- D is B, and as `tea-places.md` says takes the condition off row 6.

## 3. Two parts whose classes share a name

Form B settles it for parts joined by `Par`, if the decoder reads names by
place. Under B everything a part gives is under its place in every record, the
view now included, so `First` says which module's `View` is meant. Sketched with
two modules that each define `Msg`, `View` and `Pulse`: `vocabulary` refuses the
two together, and a decoder told a vocabulary for each place reads all nine
records back as written.

Limits:

- One thing of a part is beside its place and not under it: the subscription
  inside `InPlace(place, subscription)`. The decoder has to be told that.
- A parent written by hand that unwraps a view, as the canvas would, shows it
  under no place.
- A nested `Par` was not tried.

A, C and D add nothing here: in each, the part's `View` is written under no
place. Writing each name with its module would settle it with no place at all,
and would change every line of every trace; that was not weighed.

## 4. Recommendation

Take B, and state it in the formalization as C.

- **Formalism, rigorous and simple.** The law is the map: the pair's view names
  the pair's inputs (`TeaV.par`), and a drawer gives only what a view names
  (`click_first`). `First(v)` is read as "`v`, with every input it names
  placed": the same view, with the renaming left for the drawer to do as it
  walks. Nothing new is defined, and `Par` becomes uniform: everything a part
  gives out is in its place.
- **Implementation, useful and usable.** B is nine lines, an author writes
  nothing, the types are exact, and it is the only form that also tells two
  `View`s apart. C asks every author to mark every input and the types to lie. A
  does not work.
- **What B leaves unchecked** is one rule on each arena's drawer. It can be kept
  once, as `Performer` keeps it for modules: a function in `tea/` that a drawer
  calls on each node, which unwraps a place and hands back the `give` that
  places. Not sketched.
- **The place beside the event** is a separate choice and need not wait for this
  one or be made with it: B changes the wire and it does not.

The kernel session's bias is toward its own forms; here the kernel's form is C,
and the recommendation is against building it.
