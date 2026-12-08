"""What a test of the record is written with: what monitors record of a program
stepped by hand.
"""

from collections.abc import Iterable

from ..core.loop import step
from ..core.machine import Machine
from .monitor import Record, monitoring


def records[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    messages: Iterable[Message],
    *names: str,
) -> list[Record]:
    """What the monitors named `names` record while `program` begins, and is
    given `messages`.
    """
    records: list[Record] = []
    with monitoring(*names, into=records.append):
        state = program.init()
        for message in messages:
            state, _ = step(program, state, message)
    return records
