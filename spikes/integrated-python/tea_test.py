from dataclasses import dataclass, replace

import pytest

from adapters import Dice, Key, Keyboard, Keydown, RandomInt
from program1 import CounterModel, KeyPressed, Stepped, counter
from tea import NONE, Cancel, Loop, Program, Reply, batch, handler, into


class Bug(Exception):
    pass


def buggy_update(msg: KeyPressed | Stepped, model: CounterModel):
    if msg == Stepped(13):
        raise Bug("update")
    return counter.update(msg, model)


buggy = replace(counter, update=buggy_update)


class DescribeFailStop:
    def it_stops_at_a_throw_from_update_with_the_last_good_model(self):
        kb = Keyboard()
        loop = Loop(buggy, Dice(1).handlers, kb.sources)
        loop.dispatch(Stepped(2))
        with pytest.raises(Bug):
            loop.dispatch(Stepped(13))
        assert (loop.stopped, loop.model, kb.listeners) == (
            True,
            CounterModel(0, 2),
            [],
        )
        loop.dispatch(Stepped(5))  # dropped
        assert loop.model == CounterModel(0, 2)
        with pytest.raises(Bug):
            loop.__exit__(None, None, None)

    def it_stops_at_a_throw_from_a_handler_after_the_model_advanced(self):
        def broken(cmd: RandomInt, reply: Reply[int]) -> None:
            raise Bug("handler")

        kb = Keyboard()
        loop = Loop(counter, handler(RandomInt, broken), kb.sources)
        kb.press("ArrowUp")
        with pytest.raises(Bug):
            kb.press("KeyR")
        assert (loop.stopped, loop.model, kb.listeners) == (True, CounterModel(1), [])

    def it_resurfaces_on_exit_a_bug_the_adapter_swallowed(self):
        replies: list[Reply[int]] = []
        fallbacks: list[str] = []

        def careful(cmd: RandomInt, reply: Reply[int]) -> None:
            replies.append(reply)

        kb = Keyboard()
        loop = Loop(buggy, handler(RandomInt, careful), kb.sources)
        with pytest.raises(Bug):
            with loop:
                kb.press("KeyR")
                try:  # the adapter's own `try`, around a reply made later
                    replies[0](13)
                except Exception:
                    fallbacks.append("caught")
                    replies[0](1)
                assert (loop.stopped, loop.model) == (True, CounterModel())
                assert fallbacks == ["caught"]
        assert isinstance(loop.error, Bug)


class DescribeLateReplies:
    def it_cancels_in_flight_commands_on_stop_and_drops_their_replies(self):
        kb, dice = Keyboard(), Dice(9, deferred=True)
        with Loop(counter, dice.handlers, kb.sources) as loop:
            kb.press("KeyR")
        assert dice.cancelled == 1
        dice.release()
        assert loop.model == CounterModel()

    def it_takes_one_reply_per_command(self):
        def twice(cmd: RandomInt, reply: Reply[int]) -> None:
            reply(3)
            reply(4)

        kb = Keyboard()
        with Loop(counter, handler(RandomInt, twice), kb.sources) as loop:
            kb.press("KeyR")
            assert loop.model == CounterModel(step=3)


class DescribeIdentity:
    def it_keeps_a_source_whose_request_and_route_are_unchanged(self):
        starts: list[object] = []
        kb = Keyboard()

        def start(sub: Keydown, reply: Reply[Key]) -> Cancel:
            starts.append(sub)
            return kb.sources.table[Keydown](sub, reply)

        with Loop(
            counter, Dice(1).handlers, replace(kb.sources, table={Keydown: start})
        ):
            kb.press("ArrowUp")
            kb.press("ArrowUp")
        assert starts == [Keydown()]

    def it_collapses_two_identical_routed_subscriptions(self):
        @dataclass(frozen=True)
        class Twice:
            pass

        kb = Keyboard()
        twice = Program(
            init=(CounterModel(), NONE),
            update=counter.update,
            subscriptions=lambda m: batch(
                into(KeyPressed, Keydown()), into(KeyPressed, Keydown())
            ),
        )
        with Loop(twice, Dice(1).handlers, kb.sources) as loop:
            kb.press("ArrowUp")
            assert (len(kb.listeners), loop.model.count) == (1, 1)


def it_rejects_a_lambda_route_at_runtime():
    with pytest.raises(AssertionError):
        into(lambda n: Stepped(n), RandomInt(1, 10))
