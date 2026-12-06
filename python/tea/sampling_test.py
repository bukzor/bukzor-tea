from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea


@dataclass(frozen=True)
class Ticks(tea.Subscription[int]):
    """Numbered ticks."""


@dataclass(frozen=True)
class Pokes(tea.Subscription[None]):
    """Pokes, which carry nothing."""


type Message = (
    tea.Event[tea.Sampled[tea.Instant, int], tea.Sample[tea.Instant, int]]
    | tea.Event[Pokes, None]
)
type Seen = tuple[Message, ...]

TIME_AT_TICKS = tea.Sampled(tea.Time(), at=Ticks())


@dataclass(frozen=True)
class Recorder(tea.Machine[Seen, Message, Seen]):
    """It sees the time at each tick, and each poke. Its view is every message
    it was given, in order.
    """

    @override
    def init(self) -> tea.Next[Seen]:
        return (), ()

    @override
    def update(self, seen: Seen, msg: Message) -> tea.Next[Seen]:
        return (*seen, msg), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[object]]:
        return (TIME_AT_TICKS, Pokes())

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


class DescribeSampling:
    def it_holds_each_sampled_as_its_trigger_and_its_source(self):
        program = tea.Sampling(Recorder())
        state, _ = program.init()

        assert program.subscriptions(state) == (Ticks(), tea.Time(), Pokes())

    def it_gives_readings_to_waiting_events_in_order_and_holds_what_comes_after(
        self,
    ):
        program = tea.Sampling(Recorder())
        state, sent = program.init()
        events: list[tea.Event] = [
            tea.Event(Ticks(), 7),
            tea.Event(Pokes(), None),
            tea.Event(Ticks(), 8),
            tea.Event(tea.Time(), 100),
            tea.Event(tea.Time(), 200),
        ]
        for event in events:
            state, commands = program.update(state, event)
            sent = (*sent, *commands)

        assert program.view(state) == (
            tea.Event(TIME_AT_TICKS, tea.Sample(100, 7)),
            tea.Event(Pokes(), None),
            tea.Event(TIME_AT_TICKS, tea.Sample(200, 8)),
        )
        assert sent == (tea.Read(tea.Time()), tea.Read(tea.Time()))
