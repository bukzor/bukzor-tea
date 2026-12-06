from tea import browser, tea


class DescribeIsHeld:
    def it_checks_the_arguments_of_a_sampled_subscription(self):
        at_frame = tea.Sampled(tea.Time(tea.Instant(1)), browser.Frame())

        assert tea.is_held(at_frame, (tea.Sampled[tea.Time, browser.Frame],))
        assert not tea.is_held(at_frame, (tea.Sampled[tea.Time, browser.KeyDown],))
