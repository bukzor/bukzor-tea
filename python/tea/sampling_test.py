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


TimeAtTick = tea.Sampled[tea.Time, Tick]
type Message = TimeAtTick | Poke
type Seen = tuple[Message, ...]


@dataclass(frozen=True)
class Recorder(tea.Machine[Seen, Message, Seen]):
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
    def subscriptions(self, seen: Seen) -> Sequence[type[Message]]:
        return (TimeAtTick, Poke)

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


def time(ms: int) -> tea.Time:
    return tea.Time(tea.Instant(ms))


class DescribeSampling:
    def it_holds_each_sampled_as_its_trigger_and_its_source(self):
        program = tea.Sampling(Recorder())
        state, _ = program.init()

        assert program.subscriptions(state) == (Tick, tea.Time, Poke)

    def it_gives_readings_to_waiting_events_in_order_and_holds_what_comes_after(
        self,
    ):
        program = tea.Sampling(Recorder())
        state, caused = program.init()
        for event in (Tick(7), Poke(), Tick(8), time(100), time(200)):
            state, more = program.update(state, event)
            caused = (*caused, *more)

        assert program.view(state) == (
            tea.Sampled(time(100), Tick(7)),
            Poke(),
            tea.Sampled(time(200), Tick(8)),
        )
        assert caused == (tea.Read(tea.Time), tea.Read(tea.Time))
