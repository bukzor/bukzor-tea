import counter
from tea.testing import run


class DescribeCounter:
    def it_counts_each_click_up_or_down_between_its_buttons(self):
        clicks = (counter.Increment(), counter.Increment(), counter.Decrement())

        world = run(counter.Counter(), ((0, clicks),))

        minus, count, plus = world.shown[-1]
        assert count == 1
        assert (minus, plus) == (
            counter.Button("-", counter.Decrement()),
            counter.Button("+", counter.Increment()),
        )
