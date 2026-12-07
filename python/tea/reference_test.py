from .clock import Time
from .fixtures import Poke, Tick, Tock, Twice, Witness, time
from .loop import step
from .machine import Each
from .reference import Reference
from .sampling import Sample


class DescribeReference:
    def it_holds_each_source_its_subscriptions_name(self):
        program = Reference(Witness())
        state = program.init()

        assert program.subscriptions(state) == (
            Each(Time),
            Each(Tick),
            Each(Poke),
        )

    def it_gives_what_its_subscriptions_give_each_once_in_order(self):
        program = Reference(Twice())
        state = program.init()
        for event in (time(100), Tick(7), Poke(), time(200), Tock(8)):
            state, _ = step(program, state, event)

        assert program.view(state) == (
            Sample(time(100), Tick(7)),
            Poke(),
            Sample(time(200), Tock(8)),
        )
