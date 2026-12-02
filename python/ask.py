"""The asker, as `spec/ask/README.md` states it: it asks an interpreter to double
each number it is given, and totals the answers. Its state is the total.
"""

from tea import Cmd, Data, Msg, Program


def update(total: int, msg: Msg, level: Data) -> tuple[int, list[Cmd]]:
    match msg:
        case Msg("/ask", int(n)):
            return total, [Cmd({"double": n}, "/answer"), Cmd({"log": n}, None)]
        case Msg("/answer", int(m)):
            return total + m, []
        case _:
            return total, []


def subscriptions(total: int, level: Data) -> Data:
    return []


def view(total: int, level: Data) -> Data:
    return {"total": total}


PROGRAM = Program(
    init=(0, [Cmd("hello", None)]),
    update=update,
    subscriptions=subscriptions,
    view=view,
)
