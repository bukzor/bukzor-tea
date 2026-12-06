import ask
from tea import tea


class DescribeStep:
    def it_drops_an_event_of_a_class_the_program_does_not_hold(self):
        state, _ = tea.step(ask.ASKER, tea.UNSTARTED, None)
        state, output = tea.step(ask.ASKER, state, ask.Double(1))

        assert (state, output.caused) == (0, ())
