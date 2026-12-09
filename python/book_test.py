import ask
import book
import counter
import web
from tea import hosting, tea, testing
from traces import ASKER_PERFORMER

TEXT = "Public Opinion, by Walter Lippmann."


class DescribeBook:
    def it_shows_loading_then_the_text_once_got(self):
        loads = hosting.Performer(web.Get, web.answering({book.URL: TEXT}))

        world = testing.run(book.Book(), (), loads)

        assert world.shown == ["Loading...", TEXT]

    def it_shows_that_it_failed_if_the_get_fails(self):
        fails = hosting.Performer(web.Get, web.answering({}))

        world = testing.run(book.Book(), (), fails)

        assert world.shown == ["Loading...", "I was unable to load your book."]


class DescribeBesideACounter:
    def it_counts_and_loads_side_by_side(self):
        loads = hosting.Performer(web.Get, web.answering({book.URL: TEXT}))
        both = tea.MachinePair(counter.Counter(), book.Book())
        clicks = (counter.Increment(), counter.Increment(), counter.Decrement())

        world = testing.run(both, ((0, clicks),), loads)

        counted, text = world.shown[-1]
        (_, count, _) = counted.value
        assert (count, text.value) == (1, TEXT)

    def it_counts_loads_and_asks_in_a_row_with_an_asker(self):
        loads = hosting.Performer(web.Get, web.answering({book.URL: TEXT}))
        three = tea.MachineParallel(counter.Counter(), book.Book(), ask.Asker())
        given = (counter.Increment(), ask.Ask(5))

        world = testing.run(three, ((0, given),), loads + ASKER_PERFORMER)

        counted, text, asked = world.shown[-1]
        (_, count, _) = counted.value
        assert (count, text.value, asked.value) == (1, TEXT, ask.View(10))
