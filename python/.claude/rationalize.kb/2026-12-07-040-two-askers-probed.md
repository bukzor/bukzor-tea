---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/todo.kb/2026-12-07-000-Composition-is-an-operation.md # the task this probe is the first step of; the owner's words in it
  - python/.claude/postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md # principle 4, and "An event is an instance of its own class, with no mapper"
  - python/.claude/rationalize.md # the owner's rulings: what has been declined, and why
  - python/ask.py
  - python/canvas.py
  - python/tea/ # machine.py, pump.py, host.py, sampling.py
  - spec/README.md
---

# Two askers, probed

**Parent:** [the plan](../rationalize.md) (fortieth)

## Problem Statement

The owner, 2026-12-07: "make composition of tea machines an operation with
a congruence law", and "the two-asker probe before any composition operator
is designed". This unit is that probe and nothing more. It designs no
operator and changes nothing under `python/` or `spec/`. Another unit is
editing `python/tea/host.py` and its neighbours while you run: copy what
you need into `trash/040/` at the start and work there.

**Probe 1, two askers.** A parent, written by hand as `canvas.py` composes
its parts, that holds two `Asker`s, run on the host with the doubler. Say
what each is given. Then find the least change that lets each be given only
its own results, trying at least these, each as a small runnable tree with
its diff counted and its cost to a program's author, a host's author and
the spec stated:

- the cause carries a name and its performer echoes it (no library change);
- a mapper on the way out and in (Elm), which the owner's rulings have so
  far declined: say exactly which ruling, and what it would cost to move;
- scoping by a name the runtime adds and strips (Cycle.js's `isolate`);
- an address per instance (the BEAM);
- position, with no name (Lustre's wires);
- any other you find is less.

**Probe 2, two parts that cause nothing.** Two clocks, or two parts holding
the same subscription. Is by-value giving all that is wanted there? Say
what a parent must write, and whether anything checks that a parent hands a
part what the part's subscriptions give.

**Then, from both:** what an operation would have to be given and give (the
owner: "It is given tea machines and gives a tea machine"), stated as the
least signature each surviving option implies, without building it; whether
`Canvas` rewritten with it would keep its traces; and the congruence each
would let the spec state. And the cost and benefit of "an event is an
instance of its own class, with no mapper": kept, dropped, or moved to
another level (the owner: "consider cost/benefit of dropping or pushing to
a deeper/higher level of abstraction").

This goes to the owner for a ruling, so write the Final report for them: a
table of the options (what a program's author writes, lines changed, what
is given up), then your recommendation in three sentences, then what you
could not settle. At most 100 lines.

**Scope (only these files):** this file; `trash/040/**` (untracked).

## Steps

- [x] HEAD's `python/` and `spec/` (897ea73) copied to `trash/040/base/`
- [x] probe 1, one tree per option under `trash/040/`, each with
      `pair_test.py`: baseline, ledger, echo, position, isolate, elm, address
- [x] probe 2, two clocks (`clocks.py`), on `baseline/` and `position/`
- [x] the canvas rewritten on the operator, in `position/`
- [x] diffs counted (`trash/040/count.py`); Final report

## Decisions

- The pair hands every ask to both askers, not each to one. Which instance
  the world addresses is a second question; this way the parent has no logic
  of its own, so the bare composite shows. Right: each totals 24. Wrong: 48.
- Every tree passes pyright, ruff and pytest, with no ignore comments.

## Open Questions

None beyond the report's last section.

## Final report

**Probe 1.** In `baseline/`, the pair holds two `Asker`s, wired by hand the
way `Canvas` wires its parts. Both are handed all four `Doubled`s and each
totals 48, when its own doublings come to 24. A `Doubled` doesn't say whose
`Double` it follows, so the parent has nothing to route it by. Every option
below except `baseline` gives each asker its own 24, under test. Lines are
added or removed lines outside tests. The hand-written pair is 58.

| option | what a program's author writes | library / program lines | given up |
|---|---|---|---|
| by hand (today) | `Pair` routes by hand | 0 / 58 | correctness: 48, not 24 |
| ledger | the pair remembers who asked to double which `n` | 0 / 72 | the parent must know the part's causes; equal causes whose results differ get swapped; no operator possible |
| echo | `Asker(name)`; `Double`/`Doubled` carry `by`; the performer echoes it; a guard on `Doubled` | 0 / 94, incl. 8 lines of `spec/ask` trace | each part is still *given* every result and filters; nothing type-checks the discipline |
| elm | `Left`/`Right`; every cause wrapped `Routed(c, into=Left)`; the parent narrows `Left(event: object)` | 31 / 91 | reverses 002 and 012 (below) |
| isolate | `Isolated(scope, part)`; routing by scope, by hand | 112 / 65 | names aren't checked (two equal scopes merge); routing is still by hand |
| address | one host per asker | 0 / 10 | no composite and no shared view; the law becomes one about hosts |
| position | `tea.Par(left, right)` | 154 / 9 | composite traces nest; one message per holder where by-value gave one in all |

Elm's mapper runs into two rulings. **002** (2026-12-05): the owner couldn't
read `response_as: Kind[Message]`, a class handed over with a cause to wrap
its result, so it was removed. **012**, the owner's proposal of 2026-12-06:
"a command is doing double-duty ... split these duties". Since 012 a result
reaches a program only through a subscription it holds. `Cmd.map` needs both
back. Two costs return, and the elm tree shows each. First, `Left.event` is
`object`: the parent has to match `Left(ask.Doubled() as d)` and raise on
anything else, which is 002's "nothing connects it to the command's
Outcome". Second, the parent holds `Each(Left)` whether or not the part
holds `Each(Doubled)`, so the part's own subscriptions stop gating its
results.

Elm, isolate, position and the BEAM all reduce to one mechanism: a tag on a
cause on its way out, one host rule that gives what follows in the same tag,
and routing by tag on the way back in. They differ in who picks the tag:
the author (Elm, isolate), the runtime (the BEAM) or the structure
(position). Position alone needs no name and no hand routing. Its placed
subscription (`InFirst(Each(Doubled))`) still gates the result, so 012
holds. The host pairs a result with its cause's place, not with the cause.
`nested_test.py` runs three askers as `Par(a, Par(b, c))`.

**Probe 2.** By value is all two clocks need, and `baseline/clocks.py`
passes. The parent writes the keymap routing, and hands each frame sample
it is given once to both clocks. A paused clock is handed frames it doesn't
hold and ignores them (`case _`). Nothing checks what a parent hands: if it
forgot to hand clock `b` the frames, the type checker and every test but
`b`'s view would pass. Under `Par` each clock is handed exactly what its own
subscriptions give, and the paused clock gets no frames. That trades the
sharing for the check: the parent is given each frame once per holder.

**The operation.** Least signatures:
- broadcast (echo, ledger): `(Machine[S1,M,V1,C], Machine[S2,M,V2,C]) ->
  Machine[(S1,S2), M, (V1,V2), C]`. Both parts need the same `M`, so the
  canvas can't use it: the clock takes samples, the help takes actions.
- position: `Par(Machine[S1,M1,V1,C1], Machine[S2,M2,V2,C2]) ->
  Machine[(S1,S2), First[M1]|Second[M2], (V1,V2), First[C1]|Second[C2]]`,
  plus the host rule.
- isolate: `Isolated(Scope, Machine[S,M,V,C]) -> Machine[S, Scoped[M], V,
  Scoped[C]]`. It takes one part, so the composite is still wired by hand.
  Isolate plus a broadcast is `Par` with names.
- elm and address: none on machines.

The congruence `Par` lets the spec state: if a≈a' and b≈b', then
Par(a,b)≈Par(a',b'). Here ≈ is trace equivalence, i.e. from the first state,
given the same messages, the same causes, views and subscriptions. It holds
by construction, since every output of `Par` is a part's output, placed.

**The canvas on `Par`.** Rewritten as keymap glue around
`Par(clock, help)`. Its world tests and the clock's replay pass unchanged.
Its two traces change on 12 lines: same calls and views, but each frame
message becomes `First(...)` and the clock's held subscription becomes
`InFirst(...)`. The canvas test that steps it by hand has to place its frame.

**"An event is an instance of its own class, with no mapper."** Keep it for
authors, and move the mapper one level down. `Par` supplies the only two
mappers, `First` and `Second`, as data, not functions. Dropping the
principle (Elm) costs the typing that 002 and 012 bought.

**Recommendation.** Make composition `Par`, by position: the library's one
mapper, as data, plus one host rule, so that what follows a placed cause is
given in its place. The author writes no name and no mapper. Each part is
handed exactly what its own subscriptions give, under types, and the
congruence above can be stated. Keep names (isolate) for when the world has
to address one instance, which positions can't do unless the host knows the
program's shape.

**Not settled.**
1. Whether trace equivalence should erase placement, so that the canvas's
   traces survive `Par`, or whether traces should simply change.
2. Addressing from the world: an `Ask` meant for one asker. Not probed.
3. Pyright treats `First[E]` as invariant, so a message placed by hand must
   be written `tea.First[ClockMessage](...)`. A covariant declaration is
   untested.
4. Binary nesting (tested) versus an n-ary `Par` (typed worse).
5. `Canvas` reads `self.help.bindings`, a field outside the part's
   interface. A law over hand composition fails wherever a parent does
   that; the rewrite gives `Canvas` its own `bindings`.
6. `par.py` (135 lines) is unoptimized: `InFirst` and `InSecond` are
   duplicates.
