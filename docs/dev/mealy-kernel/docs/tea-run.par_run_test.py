"""Scratch: the run of a `Par` against its parts' runs (claim 1), and a result
reaching every part beneath the place of its cause (claim 2).
"""

import random
from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

import ask
from tea import tea
from tea.host import Started
from tea.loop import Output
from tea.machine import Each, Machine, Mealy, Next, Subscription
from tea.par import First, InPlace, Par, Second
from tea.run import begin
from tea.testing import run
from traces import ASKER_PERFORMER

# ---- parts ----


@dataclass(frozen=True)
class Tick:
    n: int


@dataclass(frozen=True)
class Msg:
    tag: str
    n: int


@dataclass(frozen=True)
class Emit(Subscription[Msg]):
    """`Msg(tag, n)` at each `Tick(n)`."""

    tag: str

    @property
    @override
    def sources(self) -> Sequence[type[object]]:
        return (Tick,)

    @override
    def step(self, event: object) -> tuple[Emit, Sequence[Msg]]:
        return self, (Msg(self.tag, event.n),) if isinstance(event, Tick) else ()


@dataclass(frozen=True)
class Note:
    tag: str
    n: int


@dataclass(frozen=True)
class Switch(Machine[int, Msg, int, Note]):
    """Subscriptions change with its state: `a` always, `b` while the count of
    messages is even, `c` while it is 1 mod 3. At a tick with `a` and `b` held,
    `a`'s message is taken, the count turns odd, and `b` is dropped before its
    message is taken; `c` is taken up and not stepped at that event.
    """

    @override
    def init(self) -> int:
        return 0

    @override
    def update(self, state: int, message: Msg) -> Next[int, Note]:
        return state + 1, (Note(message.tag, message.n),)

    @override
    def view(self, state: int) -> int:
        return state

    @override
    def subscriptions(self, state: int) -> Sequence[Subscription[Msg]]:
        return (
            Emit("a"),
            *((Emit("b"),) if state % 2 == 0 else ()),
            *((Emit("c"),) if state % 3 == 1 else ()),
        )


@dataclass(frozen=True)
class Echo(Subscription[Tick]):
    """`Tick`s, like `Each(Tick)`, but a different subscription."""

    @property
    @override
    def sources(self) -> Sequence[type[object]]:
        return (Tick,)

    @override
    def step(self, event: object) -> tuple[Echo, Sequence[Tick]]:
        return self, (event,) if isinstance(event, Tick) else ()


@dataclass(frozen=True)
class Dup(Machine[int, Tick, int, Note]):
    """Two subscriptions giving equal messages; one is dropped at odd counts."""

    @override
    def init(self) -> int:
        return 0

    @override
    def update(self, state: int, message: Tick) -> Next[int, Note]:
        return state + 1, (Note("dup", message.n),)

    @override
    def view(self, state: int) -> int:
        return state

    @override
    def subscriptions(self, state: int) -> Sequence[Subscription[Tick]]:
        return (Echo(), Each(Tick)) if state % 2 == 0 else (Echo(),)


# ---- merged_runs: Claim 1, to its description ----


def share(event: object, place: type[object]) -> tuple[bool, object]:
    """(steps?, what the part's run is given) of `event`."""
    if isinstance(event, First | Second):
        return (isinstance(event, place), event.value)
    return (True, event)


def merged_runs(a: Machine, b: Machine, events: Sequence[object]):  # pyright: ignore
    """The first output, and for each event the outputs, of `Par(a, b)`'s run,
    from the runs of `a` and `b` each stepped at its share of the events.
    """
    run_a, first_a = begin(a)
    run_b, first_b = begin(b)
    latest = {
        First: [list(first_a.subscriptions), first_a.view],
        Second: [list(first_b.subscriptions), first_b.view],
    }

    def out(place: type, o: Output) -> Output:  # pyright: ignore
        latest[place] = [list(o.subscriptions), o.view]
        other = Second if place is First else First
        mine = [InPlace(place, s) for s in o.subscriptions]
        theirs = [InPlace(other, s) for s in latest[other][0]]
        subs = mine + theirs if place is First else theirs + mine
        view = (
            (o.view, latest[other][1])
            if place is First
            else (latest[other][1], o.view)
        )
        return Output([place(c) for c in o.caused], subs, view)

    def first() -> Output:  # pyright: ignore
        return Output(
            [],
            [InPlace(First, s) for s in first_a.subscriptions]
            + [InPlace(Second, s) for s in first_b.subscriptions],
            (first_a.view, first_b.view),
        )

    firsts = first()
    per_event: list[list[Output]] = []  # pyright: ignore
    for event in events:
        outs: list[Output] = []  # pyright: ignore
        steps_a, given_a = share(event, First)
        if steps_a:
            run_a, outputs = run_a.step(given_a)
            outs += [out(First, o) for o in outputs]
        steps_b, given_b = share(event, Second)
        if steps_b:
            run_b, outputs = run_b.step(given_b)
            outs += [out(Second, o) for o in outputs]
        per_event.append(outs)
    return firsts, per_event


def listed(o: Output) -> Output:  # pyright: ignore
    return Output(list(o.caused), list(o.subscriptions), o.view)


def par_runs(a: Machine, b: Machine, events: Sequence[object]):  # pyright: ignore
    r, first = begin(Par(a, b))
    per_event = []
    for event in events:
        r, outputs = r.step(event)
        per_event.append([listed(o) for o in outputs])
    return listed(first), per_event


# ---- the parts under test ----


def parts() -> list[tuple[str, Machine, Machine]]:  # pyright: ignore
    return [
        ("asker/asker", ask.Asker(), ask.Asker()),
        ("switch/asker", Switch(), ask.Asker()),
        ("asker/switch", ask.Asker(), Switch()),
        ("dup/switch", Dup(), Switch()),
        ("switch/dup", Switch(), Dup()),
        ("dup/dup", Dup(), Dup()),
        ("switch/switch", Switch(), Switch()),
        ("par(asker,switch)/dup", Par(ask.Asker(), Switch()), Dup()),
        ("asker/par(dup,switch)", ask.Asker(), Par(Dup(), Switch())),
        ("par(dup,dup)/par(switch,asker)", Par(Dup(), Dup()), Par(Switch(), ask.Asker())),
    ]


def plain(rng: random.Random) -> object:
    match rng.randrange(5):
        case 0:
            return Tick(rng.randrange(3))
        case 1:
            return ask.Ask(rng.randrange(3))
        case 2:
            return ask.Doubled(rng.randrange(3), rng.randrange(3))
        case 3:
            return Started()
        case _:
            return Tick(rng.randrange(3))


def event(rng: random.Random, depth: int = 0) -> object:
    if depth < 2 and rng.random() < 0.5:
        return rng.choice((First, Second))(event(rng, depth + 1))
    return plain(rng)


class DescribeRunOfPar:
    def it_is_its_parts_runs_side_by_side(self):
        rng = random.Random(15)
        for name, a, b in parts():
            for _ in range(400):
                events = [event(rng) for _ in range(rng.randrange(9))]
                got = par_runs(a, b, events)
                want = merged_runs(a, b, events)
                assert got == want, (name, events)

    def it_takes_up_and_drops_subscriptions_mid_event(self):
        # not a vacuous test: the switch drops `b` and takes up `c` at a tick
        r, _ = begin(Switch())
        r, outs = r.step(Tick(1))
        assert len(outs) == 1  # b's message dropped
        assert Emit("c") in outs[0].subscriptions
        assert Emit("b") not in outs[0].subscriptions

    def it_gives_equal_messages_once(self):
        r, _ = begin(Dup())
        r, outs = r.step(Tick(1))
        assert len(outs) == 1
        r, outs = r.step(Tick(2))  # odd: only Echo held
        assert len(outs) == 1


# ---- Claim 2 ----


@dataclass(frozen=True)
class Request:
    n: int


type ParentMessage = Request | First[ask.Message] | Second[ask.Message]


@dataclass(frozen=True)
class Parent(
    Machine[
        tuple[int, int],
        ParentMessage,
        tuple[ask.View, ask.View],
        object,
    ]
):
    """Holds a `Par` of two askers; itself causes `Double(n)`, unplaced, at a
    `Request(n)`; hands each part what is in its place.
    """

    @property
    def parts(self):
        return Par(ask.Asker(), ask.Asker())

    @override
    def init(self) -> tuple[int, int]:
        return self.parts.init()

    @override
    def update(self, state: tuple[int, int], message: ParentMessage) -> Next[tuple[int, int], object]:
        match message:
            case Request(n):
                return state, (ask.Double(n),)
            case _:
                return self.parts.update(state, message)

    @override
    def view(self, state: tuple[int, int]) -> tuple[ask.View, ask.View]:
        return self.parts.view(state)

    @override
    def subscriptions(self, state: tuple[int, int]) -> Sequence[Subscription[ParentMessage]]:
        return (Each(Request), *self.parts.subscriptions(state))


class DescribeResultBeneathCause:
    def it_reaches_both_askers_of_the_parent_that_caused_it(self):
        world = run(Parent(), ((0, (Request(5), Request(7))),), ASKER_PERFORMER)

        assert world.shown[-1] == (ask.View(24), ask.View(24))

    def it_totals_the_askers_each_in_their_own_place_only_for_their_own_cause(self):
        # contrast: an ask in the first's place is doubled for the first only
        two = tea.Par(ask.Asker(), ask.Asker())
        world = run(two, ((0, (First(ask.Ask(5)),)),), ASKER_PERFORMER)

        assert world.shown[-1] == (ask.View(10), ask.View(0))
