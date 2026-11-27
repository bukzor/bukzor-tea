"""Checked by pyright, never run. Each `# pyright: ignore[rule]` asserts an
expected error (`reportUnnecessaryTypeIgnoreComment` fails the build if the
error goes away); README quotes the messages. Labels P1..P9 match the README.
"""

from dataclasses import dataclass
from typing import Never, assert_type

from tea_spike import ctor_tag as ct
from tea_spike import elm_style as es
from tea_spike import first_order as fo
from tea_spike import keyboard, random_int
from tea_spike.core import (
    NONE,
    Cmd,
    CmdLeaf,
    Handlers,
    Program,
    Reply,
    batch,
    handler,
    run,
)
from tea_spike.keyboard import Key, Keydown
from tea_spike.random_int import RandomInt

# T3: every level infers its leaf sets with no annotation beyond Model and Msg.
assert_type(ct.counter, Program[ct.CounterModel, ct.CounterMsg, RandomInt, Keydown])
assert_type(ct.app, Program[ct.AppModel, ct.AppMsg, RandomInt, Keydown])
assert_type(es.app, Program[ct.AppModel, ct.AppMsg, RandomInt, Keydown])
assert_type(fo.app, Program[fo.AppModel, fo.AppMsg, RandomInt, Keydown])


@dataclass(frozen=True)
class Beep(CmdLeaf[None, "Beep"]):
    """A second adapter's command, so a program needs two handler sets."""


def perform_beep(cmd: Beep, reply: Reply[None]) -> None:
    reply(None)


beep_handlers = handler(Beep, perform_beep)
both = random_int.handlers | beep_handlers
assert_type(both, Handlers[RandomInt | Beep])


@dataclass(frozen=True)
class Beeped:
    value: None


def noisy_update(msg: ct.Stepped | Beeped, model: int):
    return model, batch(ct.into(ct.Stepped, RandomInt(1, 2)), ct.into(Beeped, Beep()))


def no_subscriptions(model: int):
    return NONE


noisy = Program(init=(0, NONE), update=noisy_update, subscriptions=no_subscriptions)
assert_type(noisy, Program[int, ct.Stepped | Beeped, RandomInt | Beep, Never])


def runs() -> None:
    run(ct.app, random_int.handlers, keyboard.sources)
    run(es.app, random_int.handlers, keyboard.sources)
    run(fo.app, random_int.handlers, keyboard.sources)
    run(noisy, both, keyboard.sources)


# --- T2 -------------------------------------------------------------------


def p1_missing_handler() -> None:
    run(ct.app, beep_handlers, keyboard.sources)  # pyright: ignore[reportArgumentType]


def p1_forged_handler_set() -> None:
    """The raw constructor claims any set; only `handler()` should be public."""
    run(ct.app, Handlers({}), keyboard.sources)


def p2_one_adapter_removed_from_combined_set() -> None:
    run(noisy, random_int.handlers, keyboard.sources)  # pyright: ignore[reportArgumentType]


def p3_wrong_reply_type() -> None:
    def bad(cmd: RandomInt, reply: Reply[str]) -> None:
        reply("four")

    handler(RandomInt, bad)  # pyright: ignore[reportArgumentType]


# --- T1 -------------------------------------------------------------------


def p4_non_exhaustive_update(msg: ct.CounterMsg, model: ct.CounterModel):
    match msg:  # pyright: ignore[reportMatchNotExhaustive]
        case ct.KeyPressed():
            return model, NONE


def p4_program() -> None:
    Program(
        init=(ct.CounterModel(), NONE),
        update=p4_non_exhaustive_update,  # pyright: ignore[reportArgumentType]
        subscriptions=ct.counter_subscriptions,
    )


# --- routing mistakes -----------------------------------------------------


def p5_wrong_class(msg: ct.CounterMsg, model: ct.CounterModel) -> None:
    """Routing a counter's command into the app's wrapper instead of the panel's."""
    _, cmd = ct.counter.update(msg, model)
    ct.into(ct.Panel, cmd)  # pyright: ignore[reportCallIssue, reportArgumentType]


def p6_forgot_wrap(
    msg: ct.PanelMsg, model: ct.PanelModel
) -> tuple[ct.PanelModel, Cmd[ct.PanelMsg, RandomInt]]:
    match msg:
        case ct.Counter(inner):
            child, cmd = ct.counter.update(inner, model.counter)
            return ct.PanelModel(child), cmd  # pyright: ignore[reportReturnType]
        case ct.Reset():
            return ct.PanelModel(), NONE


def p7_typo_tag(
    msg: fo.PanelMsg, model: fo.PanelModel
) -> tuple[fo.PanelModel, Cmd[fo.PanelMsg, RandomInt]]:
    match msg:
        case fo.Tagged("Counter", inner):
            child, cmd = fo.counter.update(inner, model.counter)
            return fo.PanelModel(child), fo.tag("Countr", cmd)  # pyright: ignore[reportReturnType]
        case fo.Tagged("Reset"):
            return fo.PanelModel(), NONE


def p8_sub_as_cmd() -> Cmd[Key, Keydown]:
    return Keydown()  # pyright: ignore[reportReturnType]


def p9_lambda_passes_the_checker(model: ct.CounterModel):
    """Type-checks clean in every shape; `ctor_tag.into` rejects it at runtime."""
    return model, ct.into(lambda n: ct.Stepped(n), RandomInt(1, 10))


def p9_elm_lambda(model: ct.CounterModel):
    return model, es.map(lambda n: ct.Stepped(n + 0), RandomInt(1, 10))
