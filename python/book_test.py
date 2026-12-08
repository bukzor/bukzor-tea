import book
import counter
import web
from tea import tea
from tea.host import Performer
from tea.testing import run

TEXT = "Public Opinion, by Walter Lippmann."


class DescribeBook:
    def it_shows_loading_then_the_text_once_got(self):
        loads = Performer(web.Get, web.answering({book.URL: TEXT}))

        world = run(book.Book(), (), loads)

        assert world.shown == ["Loading...", TEXT]

    def it_shows_that_it_failed_if_the_get_fails(self):
        fails = Performer(web.Get, web.answering({}))

        world = run(book.Book(), (), fails)

        assert world.shown == ["Loading...", "I was unable to load your book."]


class DescribeBesideACounter:
    def it_counts_and_loads_side_by_side(self):
        loads = Performer(web.Get, web.answering({book.URL: TEXT}))
        both = tea.MachinePair(counter.Counter(), book.Book())
        clicks = (counter.Increment(), counter.Increment(), counter.Decrement())

        world = run(both, ((0, clicks),), loads)

        counted, text = world.shown[-1]
        (_, count, _) = counted.value
        assert (count, text.value) == (1, TEXT)
