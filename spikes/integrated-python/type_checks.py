"""Checked by pyright, never run. Each `# pyright: ignore[rule]` asserts an
expected error (`reportUnnecessaryTypeIgnoreComment` fails if it goes away).
A function with no ignore is a mistake the checker accepts. Labels match the
README, which quotes the messages."""

from typing import Never, assert_type

import program1 as hand
import program1_declared as decl
import program2
from adapters import (
    Clock,
    Dice,
    Draw,
    FakeGpu,
    Keyboard,
    Keydown,
    RandomInt,
    Scene,
    gpu_owner,
)
from declared import Kept, by_id, child, parent
from program1 import CounterModel, KeyPressed, Stepped, counter
from tea import NONE, Batch, Loop, Program, Reply, handler, into

# T3: every program infers its message and leaf types with no annotation.
assert_type(hand.app, Program[hand.AppModel, hand.Panel, RandomInt, Keydown])
assert_type(decl.app, Program[Kept[None], decl.Panel, RandomInt, Keydown])
assert_type(
    decl.panel, Program[Kept[None], decl.Reset | decl.Counter, RandomInt, Keydown]
)
assert_type(decl.pair, Program[Kept[None], decl.Left | decl.Right, RandomInt, Keydown])
assert_type(decl.panel.init[0].get(decl.COUNTER), CounterModel)
assert_type(decl.rows.init[0].get(decl.ROWS)[0], CounterModel)


def i1_missing_adapter() -> None:
    gpu_draw, device = gpu_owner(FakeGpu())
    Loop(program2.program, Dice(1).handlers, device | Clock().sources)  # pyright: ignore[reportArgumentType]
    Loop(program2.program, gpu_draw, device | Clock().sources)


def i2_wrong_reply_type() -> None:
    def bad(cmd: RandomInt, reply: Reply[str]) -> None:
        reply("four")

    handler(RandomInt, bad)  # pyright: ignore[reportArgumentType]


def i3_misspelt_child() -> None:
    decl.panel.init[0].get(decl.COUNTR)  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType, reportUnknownArgumentType]


def i4_wrong_message_for_the_program() -> None:
    loop = Loop(decl.app, Dice(1).handlers, Keyboard().sources)
    loop.dispatch(decl.Left(KeyPressed(hand.Key("ArrowUp"))))  # pyright: ignore[reportArgumentType]


def i5_child_constructor_of_the_wrong_message() -> None:
    child(decl.Reset, counter)  # pyright: ignore[reportArgumentType]


def i6_own_message_inferred_as_never() -> None:
    """Unannotated, the keyed list's own `Add | Remove` is solved as `Never`."""
    bare = parent((decl.ListOwn(), NONE), decl.ROWS, update=decl.list_update)
    assert_type(bare, Program[Kept[decl.ListOwn], decl.Row, RandomInt, Keydown])
    loop = Loop(bare, Dice(1).handlers, Keyboard().sources)
    loop.dispatch(decl.Add())  # pyright: ignore[reportArgumentType]


def i7_keyed_constructor_with_the_wrong_key() -> None:
    def str_ids(own: decl.ListOwn) -> tuple[str, ...]:
        return ()

    by_id(decl.Row, counter, str_ids)  # pyright: ignore[reportArgumentType]


# --- accepted, though wrong -----------------------------------------------


def a1_reading_a_child_the_parent_does_not_have() -> None:
    """`Kept` does not record its children: this raises KeyError at runtime."""
    decl.panel.init[0].get(decl.ROWS)


def a2_own_message_equal_to_a_child_constructor() -> None:
    """Accepted. At runtime the child wins and the own `update` never sees it."""

    def own_update(msg: decl.Counter, model: Kept[None]):
        return model, NONE

    parent((None, NONE), decl.COUNTER, update=own_update)


def a3_draw_with_no_device() -> None:
    """The draw reaches its device by a name only; a program that never lists
    `Device` type-checks, and its draws are dropped."""

    def update(msg: Stepped, model: None):
        return model, Draw("nowhere", Scene(0, 0))

    blind = Program(init=(None, NONE), update=update, subscriptions=lambda m: NONE)
    assert_type(blind, Program[None, Never, Draw, Never])
    gpu_draw, _ = gpu_owner(FakeGpu())
    Loop(blind, gpu_draw, Clock().sources)


def a4_lambda_route() -> None:
    """Accepted by pyright; `into` refuses it at runtime."""
    into(lambda n: Stepped(n), RandomInt(1, 10))


def a5_forged_node() -> None:
    """The core's own node classes are public and untyped inside: a `Batch`
    holding a subscription passes as any command, bypassing T2. At runtime the
    loop finds no handler for `Keydown`, raises `LookupError`, and fail-stops."""

    def update(msg: Stepped, model: None):
        return model, Batch((Keydown(),))

    forged = Program(init=(None, NONE), update=update, subscriptions=lambda m: NONE)
    Loop(forged, Dice(1).handlers, Keyboard().sources)
