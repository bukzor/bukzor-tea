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
    | tea.Reply[tea.Now, tea.Instant]
)
type Seen = tuple[Message, ...]

TIME_AT_TICKS = tea.Sampled(tea.Now(), at=Ticks())


@dataclass(frozen=True)
class Recorder(tea.Machine[Seen, Message, Seen, tea.Now]):
    """It sees the time at each tick, and each poke, and asks the time itself at
    each poke. Its view is every message it was given, in order.
    """

    @override
    def init(self) -> tea.Next[Seen, tea.Now]:
        return (), ()

    @override
    def update(self, seen: Seen, msg: Message) -> tea.Next[Seen, tea.Now]:
        match msg:
            case tea.Event(Pokes()):
                return (*seen, msg), (tea.Now(),)
            case _:
                return (*seen, msg), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[object]]:
        return (TIME_AT_TICKS, Pokes())

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


def run(
    messages: Sequence[
        tea.Event[tea.Subscription[object], object]
        | tea.Reply[tea.Command[object], object]
    ],
) -> tuple[Seen, Sequence[tea.Command[object]]]:
    """What the recorder, sampled, has seen after `messages`, and every command
    sent.
    """
    program = tea.Sampling(Recorder())
    state, sent = program.init()
    for message in messages:
        state, commands = program.update(state, message)
        sent = (*sent, *commands)
    return program.view(state), sent


class DescribeSampling:
    def it_holds_each_sampled_as_what_it_is_read_at(self):
        program = tea.Sampling(Recorder())
        state, _ = program.init()

        assert program.subscriptions(state) == (Ticks(), Pokes())

    def it_gives_the_reading_and_the_events_value_and_holds_what_comes_after(self):
        seen, sent = run(
            [
                tea.Event(Ticks(), 7),
                tea.Event(Pokes(), None),
                tea.Reply(tea.Now(), 5000),
            ]
        )

        assert seen == (
            tea.Event(TIME_AT_TICKS, tea.Sample(5000, 7)),
            tea.Event(Pokes(), None),
        )
        assert sent == (tea.Now(), tea.Now())

    def it_tells_its_own_replies_from_the_programs(self):
        seen, _ = run(
            [
                tea.Event(Pokes(), None),
                tea.Event(Ticks(), 7),
                tea.Reply(tea.Now(), 100),  # the poke's
                tea.Reply(tea.Now(), 200),  # the tick's
            ]
        )

        assert seen == (
            tea.Event(Pokes(), None),
            tea.Event(TIME_AT_TICKS, tea.Sample(200, 7)),
            tea.Reply(tea.Now(), 100),
        )
