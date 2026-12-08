"""What a host is asked to do when what a program holds or shows changes,
`Hold` and `Show`; and `Changes`, the mealy machine that gives them. It is for
a program's outputs what `Sampled` is for its inputs: `Sampled` makes messages
of the events a host gives, and `Changes` makes causes of what a program gives.
"""

from collections.abc import Sequence
from dataclasses import dataclass

from .loop import Output
from .machine import Source, key, sources_of


@dataclass(frozen=True)
class Hold:
    """That `sources` run: those the subscriptions the program holds name. The
    others may stop, as no subscription held could tell their events were left
    out. They are every class held, whatever gives it, `Started` and the
    results of causes among them; so a source's module looks among them for
    each class its events are of, its own or one above it.
    """

    sources: Sequence[Source]


@dataclass(frozen=True)
class Show[View]:
    """That `view` be shown."""

    view: View


@dataclass(frozen=True)
class Changes[View]:
    """A mealy machine over a program's outputs, at the last one's `Hold` and
    `Show`, if it has been given one. At each output it gives `Hold` of the
    sources its subscriptions name, unless they are, as a set, those `held`;
    and `Show` of its view, unless it is equal to the one `shown` (`key`). A
    source is a class, equal to itself alone.
    """

    held: Hold | None = None
    shown: Show[View] | None = None

    def step[Message, Caused](
        self, output: Output[Message, View, Caused]
    ) -> tuple[Changes[View], Sequence[Hold | Show[View]]]:
        hold, show = Hold(sources_of(output.subscriptions)), Show(output.view)
        held = self.held is not None and set(self.held.sources) == set(hold.sources)
        shown = key(show) == key(self.shown)
        changes = (*(() if held else (hold,)), *(() if shown else (show,)))
        return Changes(hold, show), changes
