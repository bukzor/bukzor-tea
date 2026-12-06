from .loop import UNSTARTED, step
from .machine_test import Counter, Poke


class DescribeStep:
    def it_drops_an_event_the_program_does_not_hold(self):
        state, _ = step(Counter(by=1), UNSTARTED, None)
        state, output = step(Counter(by=1), state, Poke())

        assert (state, output.caused) == (0, ())
