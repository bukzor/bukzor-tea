import pickle
from typing import Any

import pytest

import program1 as hand
import program1_declared as decl
from adapters import Dice, Key, Keyboard, RandomInt
from declared import Kept
from program1 import CounterModel, KeyPressed, Stepped, counter
from tea import NONE, Loop, Program, at, into


def counter_of(app: object, model: Any) -> CounterModel:
    if app is hand.app:
        return model.panel.counter
    else:
        return model.get(decl.PANEL).get(decl.COUNTER)


@pytest.mark.parametrize("app", [hand.app, decl.app], ids=["hand", "declared"])
class DescribeProgram1:
    def it_steps_by_the_reply_two_levels_down(self, app: Program[Any, Any, Any, Any]):
        kb, dice = Keyboard(), Dice(4)
        with Loop(app, dice.handlers, kb.sources) as loop:
            kb.press("KeyR")
            kb.press("ArrowUp")
            assert counter_of(app, loop.model) == CounterModel(count=4, step=4)

    def it_resets_on_escape(self, app: Program[Any, Any, Any, Any]):
        kb, dice = Keyboard(), Dice(4)
        with Loop(app, dice.handlers, kb.sources) as loop:
            kb.press("ArrowUp")
            kb.press("Escape")
            assert counter_of(app, loop.model) == CounterModel()

    def it_gives_each_route_its_own_listener(self, app: Program[Any, Any, Any, Any]):
        kb = Keyboard()
        with Loop(app, Dice(1).handlers, kb.sources):
            assert len(kb.listeners) == 2  # the counter's and the panel's reset


def it_writes_the_same_routes_a_parent_writes_by_hand():
    key = KeyPressed(Key("KeyR"))
    _, by_decl = decl.app.update(decl.Panel(decl.Counter(key)), decl.app.init[0])
    leaf = into(Stepped, RandomInt(1, 10))
    assert by_decl == into(decl.Panel, into(decl.Counter, leaf))
    _, by_hand = hand.app.update(hand.Panel(hand.Counter(key)), hand.AppModel())
    assert by_hand == into(hand.Panel, into(hand.Counter, leaf))
    assert pickle.loads(pickle.dumps(by_decl)) == by_decl


def it_routes_two_children_independently():
    with Loop(decl.pair, Dice(1).handlers, Keyboard().sources) as loop:
        loop.dispatch(decl.Left(KeyPressed(Key("ArrowUp"))))
        model: Kept[None] = loop.model
        assert model.children == {
            decl.Left: CounterModel(1),
            decl.Right: CounterModel(),
        }


class DescribeKeyedRows:
    def it_starts_and_drops_rows_as_the_own_state_lists_them(self):
        kb = Keyboard()
        with Loop(decl.rows, Dice(1).handlers, kb.sources) as loop:
            loop.dispatch(decl.Add())
            loop.dispatch(decl.Add())
            kb.press("ArrowUp")
            assert loop.model.get(decl.ROWS) == {0: CounterModel(1), 1: CounterModel(1)}
            loop.dispatch(decl.Remove(0))
            assert loop.model.get(decl.ROWS) == {1: CounterModel(1)}
            assert len(kb.listeners) == 1

    def it_routes_a_row_command_through_its_key(self):
        model = decl.rows.update(decl.Add(), decl.rows.init[0])[0]
        _, cmd = decl.rows.update(decl.Row(0, KeyPressed(Key("KeyR"))), model)
        assert cmd == into(at(decl.Row, 0), into(Stepped, RandomInt(1, 10)))

    def it_drops_a_late_reply_to_a_removed_row(self):
        kb, dice = Keyboard(), Dice(7, deferred=True)
        with Loop(decl.rows, dice.handlers, kb.sources) as loop:
            loop.dispatch(decl.Add())
            kb.press("KeyR")
            loop.dispatch(decl.Remove(0))
            before = loop.model
            dice.release()
            assert loop.model == before


def it_keeps_child_models_comparable():
    assert decl.panel.init[0] == Kept(None, {decl.Counter: counter.init[0]})
    assert decl.panel.init[1] == NONE
