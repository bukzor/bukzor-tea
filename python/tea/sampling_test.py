from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea


@dataclass(frozen=True)
class Tick:
    """A numbered tick."""

    n: int


@dataclass(frozen=True)
class Poke:
    """A poke, which carries nothing."""


type TimeAtTick = tea.Sample[tea.Time, Tick]
type Message = TimeAtTick | Poke
type Seen = tuple[Message, ...]


@dataclass(frozen=True)
class Witness(tea.Machine[Seen, Message, Seen]):
    """It sees the time at each tick, and each poke. Its view is every message
    it was given, in order.
    """

    @override
    def init(self) -> tea.Next[Seen]:
        return (), ()

    @override
    def update(self, seen: Seen, message: Message) -> tea.Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[Message]]:
        return (tea.Sampled(tea.Time, at=Tick), tea.Each(Poke))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class UntilPoked(Witness):
    """A witness that holds the time at each tick only until it is poked."""

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[Message]]:
        return (tea.Each(Poke),) if Poke() in seen else super().subscriptions(seen)


@dataclass(frozen=True)
class Twice(Witness):
    """A witness that holds each of its subscriptions twice."""

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[Message]]:
        return (*super().subscriptions(seen), *super().subscriptions(seen))


def time(ms: int) -> tea.Time:
    return tea.Time(tea.Instant(ms))


class DescribeSampled:
    def it_matches_a_sample_of_its_source_taken_at_its_class_only(self):
        at_tick = tea.Sample(time(1), Tick(7))

        assert tea.Sampled(tea.Time, at=Tick).match(at_tick) == at_tick
        assert tea.Sampled(tea.Time, at=Poke).match(at_tick) is None
        assert tea.Sampled(Poke, at=Tick).match(at_tick) is None

    def it_gives_the_latest_reading_at_each_event_it_is_taken_at(self):
        machine: tea.Mealy[TimeAtTick] = tea.Sampled(tea.Time, at=Tick)
        given: list[TimeAtTick] = []
        for event in (Tick(6), time(100), time(150), Tick(7), Poke(), Tick(8)):
            machine, more = machine.step(event)
            given += more

        assert given == [
            tea.Sample(time(150), Tick(7)),
            tea.Sample(time(150), Tick(8)),
        ]


class DescribeSampling:
    def it_holds_each_sampled_as_the_two_classes_it_names(self):
        program = tea.Sampling(Witness())
        state, _ = program.init()

        assert program.subscriptions(state) == (
            tea.Each(tea.Time),
            tea.Each(Tick),
            tea.Each(Poke),
        )

    def it_gives_readings_to_waiting_events_in_order_and_holds_what_comes_after(
        self,
    ):
        program = tea.Sampling(Witness())
        state, caused = program.init()
        for event in (Tick(7), Poke(), Tick(8), time(100), time(200)):
            state, more = program.update(state, event)
            caused = (*caused, *more)

        assert program.view(state) == (
            tea.Sample(time(100), Tick(7)),
            Poke(),
            tea.Sample(time(200), Tick(8)),
        )
        assert caused == (tea.Read(tea.Time), tea.Read(tea.Time))

    def it_gives_an_event_once_however_many_of_its_subscriptions_match_it(self):
        program = tea.Sampling(Twice())
        state, caused = program.init()
        for event in (Tick(7), Poke(), time(100), time(200)):
            state, more = program.update(state, event)
            caused = (*caused, *more)

        assert program.view(state) == (tea.Sample(time(100), Tick(7)), Poke())
        assert caused == (tea.Read(tea.Time),)

    def it_gives_an_event_only_if_the_program_holds_it_at_its_turn(self):
        program = tea.Sampling(UntilPoked())
        state, _ = tea.step(program, tea.UNSTARTED, None)
        for event in (Tick(7), Poke(), Tick(8), Poke(), time(100), time(200)):
            state, _ = tea.step(program, state, event)

        # Tick(8)'s sample is dropped, but only once its reading is taken: the
        # second poke waits behind it.
        assert program.view(state) == (
            tea.Sample(time(100), Tick(7)),
            Poke(),
            Poke(),
        )
