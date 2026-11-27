"""Q2 (plain equality), D2 (identity without keys), and pickling, per shape."""

import math
import pickle
from dataclasses import dataclass

import pytest

from tea_spike import ctor_tag as ct
from tea_spike import elm_style as es
from tea_spike import first_order as fo
from tea_spike.core import NONE, Handlers, Reply, SubLeaf, handler, perform
from tea_spike.keyboard import Key, Keydown
from tea_spike.random_int import RandomInt


def fake_random(cmd: RandomInt, reply: Reply[int]) -> None:
    reply(cmd.max)


fakes: Handlers[RandomInt] = handler(RandomInt, fake_random)

R = Key("KeyR")


def test_ctor_update_two_levels_deep():
    msg = ct.Panel(ct.Counter(ct.KeyPressed(R)))
    expected = ct.into(
        ct.Panel, ct.into(ct.Counter, ct.into(ct.Stepped, RandomInt(1, 10)))
    )
    _, cmd = ct.app.update(msg, ct.AppModel())
    assert cmd == expected
    assert cmd != ct.into(
        ct.Panel, ct.into(ct.Counter, ct.into(ct.Stepped, RandomInt(1, 9)))
    )
    assert perform(cmd, fakes) == [ct.Panel(ct.Counter(ct.Stepped(10)))]


def test_first_order_update_two_levels_deep():
    msg = fo.Tagged("Panel", fo.Tagged("Counter", fo.Tagged("Key", R)))
    _, cmd = fo.app.update(msg, fo.AppModel())
    assert cmd == fo.tag("Panel", fo.tag("Counter", fo.tag("Step", RandomInt(1, 10))))
    assert perform(cmd, fakes) == [
        fo.Tagged("Panel", fo.Tagged("Counter", fo.Tagged("Step", 10)))
    ]


def test_elm_update_two_levels_deep():
    msg = ct.Panel(ct.Counter(ct.KeyPressed(R)))
    _, cmd = es.app.update(msg, ct.AppModel())
    expected = es.map(
        ct.Panel, es.map(es.from_counter, es.map(es.got_step, RandomInt(1, 10)))
    )
    assert cmd == expected
    assert perform(cmd, fakes) == [ct.Panel(ct.Counter(ct.Stepped(10)))]


def test_elm_lambda_breaks_equality():
    def a(n: int) -> ct.Stepped:
        return ct.Stepped(n)

    assert es.map(a, RandomInt(1, 2)) != es.map(
        lambda n: ct.Stepped(n), RandomInt(1, 2)
    )


def test_ctor_rejects_lambda_at_runtime():
    with pytest.raises(AssertionError):
        ct.into(lambda n: ct.Stepped(n), RandomInt(1, 10))


def test_no_op_at_any_depth_is_none():
    _, cmd = ct.app.update(ct.Panel(ct.Counter(ct.Stepped(3))), ct.AppModel())
    assert cmd == NONE


def test_subscription_identity_is_hash_and_eq():
    """D2: a reconcile keyed by the subscription value itself, no key function."""
    before = {ct.app.subscriptions(ct.AppModel())}
    after = {ct.app.subscriptions(ct.AppModel(ct.PanelModel(ct.CounterModel(5))))}
    assert before == after


@pytest.mark.parametrize(
    "value",
    [
        ct.app.subscriptions(ct.AppModel()),
        fo.app.subscriptions(fo.AppModel()),
        ct.app.update(ct.Panel(ct.Counter(ct.KeyPressed(R))), ct.AppModel())[1],
        es.app.update(ct.Panel(ct.Counter(ct.KeyPressed(R))), ct.AppModel())[1],
    ],
)
def test_pickle_round_trip(value: object):
    assert pickle.loads(pickle.dumps(value)) == value


def test_elm_lambda_does_not_pickle():
    with pytest.raises((pickle.PicklingError, AttributeError)):
        pickle.dumps(es.map(lambda n: ct.Stepped(n), RandomInt(1, 2)))


# --- field types that break equality or hashing ----------------------------


@dataclass(frozen=True)
class Watch[T](SubLeaf[None, "Watch[T]"]):
    value: T


def test_list_field_equal_but_unhashable():
    assert Watch([1, 2]) == Watch([1, 2])
    with pytest.raises(TypeError, match="unhashable"):
        hash(Watch([1, 2]))


def test_dict_field_equal_but_unhashable():
    assert Watch({"a": 1}) == Watch({"a": 1})
    with pytest.raises(TypeError, match="unhashable"):
        hash(Watch({"a": 1}))


def test_nan_field_never_equal_even_to_itself():
    """Python 3.13's dataclass `__eq__` compares field by field, so the `is`
    shortcut of tuple comparison no longer applies: a NaN-holding subscription
    would be restarted on every reconcile."""
    nan = math.nan
    assert Watch(nan) != Watch(nan)
    assert Watch(nan) not in {Watch(nan)}
    assert (nan,) == (nan,)  # the shortcut that 3.13 dataclasses lost


def test_numeric_tower_conflates():
    """1, 1.0 and True are equal and hash equal, so they are one subscription."""
    assert Watch(1) == Watch(1.0) == Watch(True)
    assert len({Watch(1), Watch(1.0), Watch(True)}) == 1


def test_classes_differ_even_with_equal_fields():
    @dataclass(frozen=True)
    class Other(SubLeaf[None, "Other"]):
        pass

    assert Keydown() != Other()
