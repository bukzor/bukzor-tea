import random
import re
import shutil
import subprocess
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Literal, Never, assert_type

import pytest

from ..host.testing import gives
from .clock import Time
from .fixtures import (
    Counter,
    Double,
    Doubled,
    Doubling,
    FirstDoubled,
    Poke,
    PokedMessage,
    Tick,
    TimesPokesOnceTicked,
    Tock,
    Twice,
    Witness,
    time,
)
from .loop import Output
from .machine import Each, Machine, Placed, Source, Subscription
from .par import InPlace, MachinePair, MachineParallel
from .run import begin
from .sampling import Sample, Sampled
from .started import Started

type Part = Machine[object, object, object, object]
type RowOutput = Output[
    Placed[int, object], tuple[Placed[int, object], ...], Placed[int, object]
]


def of_a_source(event: object, sources: Sequence[Source]) -> bool:
    """Whether `event` is an event of one of `sources`: of its class, in no
    place or in places at any depth.
    """
    while isinstance(event, Placed):
        event = event.value
    return isinstance(event, tuple(sources))


class DescribeInPlace:
    def it_gives_what_its_subscription_gives_at_events_in_no_place_or_its_own(self):
        in_first = InPlace(0, Each(Tick))
        events = (Tick(1), Placed(0, Tick(2)), Placed(1, Tick(3)))

        assert gives(in_first, events) == [Placed(0, Tick(1)), Placed(0, Tick(2))]

    def it_nests(self):
        in_second_first = InPlace(1, InPlace(0, Each(Tick)))
        events = (
            Tick(1),
            Placed(0, Tick(2)),
            Placed(1, Placed(0, Tick(3))),
            Placed(1, Tick(4)),
        )

        assert gives(in_second_first, events) == [
            Placed(1, Placed(0, Tick(1))),
            Placed(1, Placed(0, Tick(3))),
            Placed(1, Placed(0, Tick(4))),  # in no place, within the second
        ]

    def it_gives_the_same_at_its_sources_events_alone(self):
        placed = InPlace(1, InPlace(0, Sampled(Time, at=Tick)))
        events = (
            *(time(1), Placed(1, Placed(0, Tick(1))), Placed(1, time(2))),
            *(Placed(1, Placed(0, time(3))), Poke(), Placed(1, Placed(0, Poke()))),
            *(Placed(1, Placed(0, Tick(2))), Placed(0, Tick(3)), Tick(4)),
        )
        at_sources = [e for e in events if of_a_source(e, placed.sources)]

        assert gives(placed, events) == [
            Placed(1, Placed(0, Sample(time(1), Tick(1)))),
            Placed(1, Placed(0, Sample(time(3), Tick(2)))),
            Placed(1, Placed(0, Sample(time(3), Tick(4)))),
        ]
        assert gives(placed, at_sources) == gives(placed, events)


def listed[Message, View, Caused](
    output: Output[Message, View, Caused],
) -> Output[Message, View, Caused]:
    """`output`, its sequences as lists: so outputs equal as sequences are `==`."""
    return Output(list(output.caused), list(output.subscriptions), output.view)


def row_run(parts: Sequence[Part], events: Iterable[object]) -> list[list[RowOutput]]:
    """The first state's output, then each event's outputs, of the run of
    `MachineParallel(*parts)`.
    """
    run, output = begin(MachineParallel(*parts))
    outputs = [[listed(output)]]
    for event in events:
        run, more = run.step(event)
        outputs.append([listed(o) for o in more])
    return outputs


def share(event: object, place: int) -> Sequence[object]:
    """What the part at `place` is given of `event`: one in no place, as itself;
    one at `place`, the value placed; one at another place, nothing.
    """
    if not isinstance(event, Placed):
        return (event,)
    elif event.place == place:
        return (event.value,)
    else:
        return ()


def beside(
    latest: Sequence[Output[object, object, object]], caused: Sequence[object], at: int
) -> RowOutput:
    """The output of a row whose parts' latest outputs are `latest`, of a call
    of the part at `at` that caused `caused`.
    """
    subscriptions: list[Subscription[Placed[int, object]]] = [
        InPlace(i, s) for i, output in enumerate(latest) for s in output.subscriptions
    ]
    view = tuple(Placed(i, output.view) for i, output in enumerate(latest))
    return Output([Placed(at, c) for c in caused], subscriptions, view)


def side_by_side(
    parts: Sequence[Part], events: Iterable[object]
) -> list[list[RowOutput]]:
    """The first state's output, then each event's outputs, of the runs of
    `parts` side by side: each stepped at its share of each event, in order;
    at each, its outputs, each beside the others' latest, and what it caused at
    its place.
    """
    begun = [begin(part) for part in parts]
    runs = [run for run, _ in begun]
    latest = [output for _, output in begun]
    outputs = [[beside(latest, (), 0)]]
    for event in events:
        at_event: list[RowOutput] = []
        for i in range(len(parts)):
            for given in share(event, i):
                runs[i], more = runs[i].step(given)
                for latest[i] in more:
                    at_event.append(beside(latest, latest[i].caused, i))
        outputs.append(at_event)
    return outputs


UNPLACED = (time(1), time(2), Tick(1), Tock(2), Poke(), Started(), Doubled(1, 2))


def an_event(rng: random.Random, depth: int = 0) -> object:
    """An event of `UNPLACED`, in no place or in up to two, each of the first
    three.
    """
    if depth < 2 and rng.random() < 0.5:
        return Placed(rng.randrange(3), an_event(rng, depth + 1))
    else:
        return rng.choice(UNPLACED)


class DescribeRunOfARow:
    @pytest.mark.parametrize(
        "parts",
        [
            pytest.param((Counter(by=1), Witness()), id="counter, witness"),
            pytest.param((Twice(), Twice()), id="twice, twice"),
            pytest.param(
                (FirstDoubled(ns=(1, 2)), TimesPokesOnceTicked()), id="doubler, poked"
            ),
            pytest.param(
                (TimesPokesOnceTicked(), FirstDoubled(ns=(1,))), id="poked, doubler"
            ),
            pytest.param(
                (MachinePair(Witness(), FirstDoubled(ns=(1,))), TimesPokesOnceTicked()),
                id="(witness, doubler), poked",
            ),
            pytest.param(
                (Twice(), MachinePair(TimesPokesOnceTicked(), Counter(by=2))),
                id="twice, (poked, counter)",
            ),
            pytest.param(
                (Witness(), FirstDoubled(ns=(1,)), TimesPokesOnceTicked()),
                id="witness, doubler, poked",
            ),
            pytest.param(
                (Twice(), MachineParallel(Counter(by=2), Witness()), Twice()),
                id="twice, (counter, witness), twice",
            ),
        ],
    )
    def it_is_its_parts_runs_side_by_side(self, parts: Sequence[Part]):
        rng = random.Random(46)
        for _ in range(300):
            events = [an_event(rng) for _ in range(rng.randrange(9))]

            assert row_run(parts, events) == side_by_side(parts, events), events


class DescribeWhatTheRunOfARowAsserts:
    """What the checker lets through of a row of more than three parts, each
    place an `int`.
    """

    def it_refuses_a_message_at_no_place_of_the_row(self):
        row = MachineParallel(*[Counter(by=1)] * 4)
        message = Placed(4, Tick(1))

        with pytest.raises(AssertionError, match=re.escape(f"{message!r} is at no")):
            _ = row.update(row.init(), message)

    def it_refuses_a_state_of_another_row(self):
        row = MachineParallel(*[Counter(by=1)] * 4)

        with pytest.raises(AssertionError, match=re.escape("(0, 0, 0) is no state")):
            _ = row.view((0, 0, 0))

    def it_drops_an_event_the_world_gives_past_the_row_as_none_holds_it(self):
        row = MachineParallel(*[Counter(by=1)] * 4)

        run, _ = begin(row)
        run, _ = run.step(Placed(4, Tick(1)))
        _, outputs = run.step(Placed(3, Tick(2)))

        assert outputs[-1].view == tuple(
            Placed(i, n) for i, n in enumerate((0, 0, 0, 1))
        )


type Pokes = tuple[PokedMessage, ...]


class DescribeTheTypeOfARow:
    """A row's type is said by signatures the checker does not hold to its body.
    It checks this test against them; the tests that run a row hold the body to
    the same places.
    """

    def it_types_each_place_by_its_part_to_three_unlike_parts(self):
        counts, doubles, pokes = (
            Counter(by=1),
            FirstDoubled(ns=()),
            TimesPokesOnceTicked(),
        )

        _ = assert_type(
            MachinePair(counts, doubles),
            Machine[
                tuple[int, Doubling],
                Placed[Literal[0], Tick] | Placed[Literal[1], Started | Doubled],
                tuple[Placed[Literal[0], int], Placed[Literal[1], int | None]],
                Placed[Literal[0], Never] | Placed[Literal[1], Double],
            ],
        )
        _ = assert_type(
            MachineParallel(doubles, counts),
            Machine[
                tuple[Doubling, int],
                Placed[Literal[0], Started | Doubled] | Placed[Literal[1], Tick],
                tuple[Placed[Literal[0], int | None], Placed[Literal[1], int]],
                Placed[Literal[0], Double] | Placed[Literal[1], Never],
            ],
        )
        _ = assert_type(
            MachineParallel(counts, doubles, pokes),
            Machine[
                tuple[int, Doubling, Pokes],
                Placed[Literal[0], Tick]
                | Placed[Literal[1], Started | Doubled]
                | Placed[Literal[2], PokedMessage],
                tuple[
                    Placed[Literal[0], int],
                    Placed[Literal[1], int | None],
                    Placed[Literal[2], Pokes],
                ],
                Placed[Literal[0], Never]
                | Placed[Literal[1], Double]
                | Placed[Literal[2], Never],
            ],
        )

    def it_types_each_place_an_int_of_parts_of_one_type(self):
        _ = assert_type(
            MachineParallel(*[Counter(by=1)] * 4),
            Machine[
                tuple[int, ...],
                Placed[int, Tick],
                tuple[Placed[int, int], ...],
                Placed[int, Never],
            ],
        )


REFUSED = Path(__file__).with_name("test_par_refused.py")
"""What the checker is expected to refuse."""


class DescribeWhatTheCheckerRefusesOfARow:
    def it_refuses_each_call_of_test_par_refused(self, tmp_path: Path):
        refused = shutil.copy(REFUSED, tmp_path)
        checked = subprocess.run(
            ("basedpyright", refused),
            cwd=REFUSED.parents[2],
            capture_output=True,
            text=True,
            check=False,
        )

        lines = list(enumerate(REFUSED.read_text().splitlines(), start=1))
        calls = [n for n, line in lines if line.startswith("    _ = ")]
        refused = [n for n, _ in lines if f"{REFUSED.name}:{n}:" in checked.stdout]
        assert refused == calls, checked.stdout
        assert checked.stdout.count(" - error: ") == len(calls), checked.stdout
