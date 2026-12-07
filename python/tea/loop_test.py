from .loop import step
from .machine_test import Counter, Poke


class DescribeStep:
    def it_drops_an_event_the_program_does_not_hold(self):
        program = Counter(by=1)
        state, output = step(program, program.init(), Poke())

        assert (state, output.caused) == (0, ())
