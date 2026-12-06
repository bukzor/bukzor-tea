from tea import tea
from tea.machine_test import Counter, Poke


class DescribeStep:
    def it_drops_an_event_the_program_does_not_hold(self):
        state, _ = tea.step(Counter(by=1), tea.UNSTARTED, None)
        state, output = tea.step(Counter(by=1), state, Poke())

        assert (state, output.caused) == (0, ())
