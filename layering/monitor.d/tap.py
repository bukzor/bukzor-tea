"""A monitor read two ways. Where machines are composed, `tea.Monitor(name, m)`
is a marker for `m`, and nothing reads it. Where a run is made, `monitored`
reads it: each marker whose name it is handed becomes a `Tap` of `m`, which
gives each call of `m` as a record to the sink handed with that name. No sink
is found by name while the run steps.

`Recording` is the same reading kept strict: a mealy machine over a run's
events, whose sink is a list that lives for one step, and whose output is the
records.
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass
from typing import TypeIs, cast, override

from tea.core.core import Machine, Mealy, Next, Output, Run, Subscription, begin
from tea.record.monitor import Began, Held, Monitor, Record, Showed, Sink, Updated

get_field: Callable[[object, str], object] = getattr  # typed `object`, not `Any`


@dataclass(frozen=True)
class Tap[State, Message, View, Caused](Machine[State, Message, View, Caused]):
    """`machine`, unchanged, each call of it given to `sink` as a record of
    `name`: what `Monitor` does today while `name` is monitored.
    """

    name: str
    machine: Machine[State, Message, View, Caused]
    sink: Sink

    @override
    def init(self) -> State:
        state = self.machine.init()
        self.sink(Began(self.name))
        return state

    @override
    def update(self, state: State, message: Message) -> Next[State, Caused]:
        state, caused = self.machine.update(state, message)
        self.sink(Updated(self.name, message, caused))
        return state, caused

    @override
    def view(self, state: State) -> View:
        view = self.machine.view(state)
        self.sink(Showed(self.name, view))
        return view

    @override
    def subscriptions(self, state: State) -> Sequence[Subscription[Message]]:
        subscriptions = self.machine.subscriptions(state)
        self.sink(Held(self.name, subscriptions))
        return subscriptions


def monitored[S, M, V, C](
    machine: Machine[S, M, V, C], into: Mapping[str, Sink]
) -> Machine[S, M, V, C]:
    """`machine`, each monitor of a name in `into` a tap of that name's sink.
    A monitor is found in a dataclass's field, or a tuple held in one, at any
    depth; one reached only through a function is not. Only the path to each is
    rebuilt.
    """
    return cast(Machine[S, M, V, C], tapped(machine, into))  # a tap keeps its types


def tapped(node: object, into: Mapping[str, Sink]) -> object:
    if is_tuple(node):
        parts = tuple(tapped(part, into) for part in node)
        changed = any(new is not old for new, old in zip(parts, node, strict=True))
        return parts if changed else node
    elif is_dataclass(node) and not isinstance(node, type):
        olds = {f.name: get_field(node, f.name) for f in fields(node)}
        news = {name: tapped(old, into) for name, old in olds.items()}
        if all(news[name] is old for name, old in olds.items()):
            rebuilt = node
        else:
            # Past `__new__` and `__init__`, which a row overrides; frozen
            # fields are set as a dataclass's own `__init__` sets them.
            rebuilt = object.__new__(type(node))
            for name, new in news.items():
                object.__setattr__(rebuilt, name, new)
        if is_monitor(rebuilt) and rebuilt.name in into:
            return Tap(rebuilt.name, rebuilt.machine, into[rebuilt.name])
        else:
            return rebuilt
    else:
        return node


def is_tuple(value: object) -> TypeIs[tuple[object, ...]]:
    return isinstance(value, tuple)


def is_monitor(value: object) -> TypeIs[Monitor[object, object, object, object]]:
    return isinstance(value, Monitor)


@dataclass(frozen=True)
class Stepped[Message, View, Caused]:
    """What a run gave at one event, and the records its monitors made."""

    outputs: Sequence[Output[Message, View, Caused]]
    records: Sequence[Record]


@dataclass(frozen=True)
class Recording[S, M, V, C](Mealy[Stepped[M, V, C]]):
    """`run`, its program's monitors of `names` recorded. Its run holds the
    program as it was composed, markers and all; each step taps a copy.
    """

    run: Run[S, M, V, C]
    names: frozenset[str]

    @override
    def step(
        self, event: object
    ) -> tuple[Recording[S, M, V, C], Sequence[Stepped[M, V, C]]]:
        records: list[Record] = []
        program = monitored(self.run.program, dict.fromkeys(self.names, records.append))
        run, outputs = Run(program, self.run.state, self.run.machines).step(event)
        kept = Run(self.run.program, run.state, run.machines)
        return Recording(kept, self.names), (Stepped(outputs, records),)


def recording[S, M, V, C](
    program: Machine[S, M, V, C], names: frozenset[str]
) -> tuple[Recording[S, M, V, C], Stepped[M, V, C]]:
    """`program`'s run begun, as `begin` begins it, and recorded."""
    records: list[Record] = []
    run, first = begin(monitored(program, dict.fromkeys(names, records.append)))
    kept = Run(program, run.state, run.machines)
    return Recording(kept, names), Stepped((first,), records)
