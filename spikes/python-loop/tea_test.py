import asyncio
import math
import pickle
import threading
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import datetime
from typing import Any

import pytest

from tea import NONE, Cancel, Loop, Program, Reply, Step, Tag, Tagged, batch


@dataclass(frozen=True)
class Now:
    """A command whose handler replies synchronously with `value`."""

    value: object = None


@dataclass(frozen=True)
class Slow:
    n: int = 0


@dataclass(frozen=True)
class Keydown:
    pass


@dataclass(frozen=True)
class Timer:
    ms: float
    id: object = 1


def prog[M](
    init: M,
    update: Callable[[Any, M], tuple[M, object]],
    subs: Callable[[M], object] = lambda _: NONE,
    cmd: object = NONE,
) -> Program[M]:
    return Program((init, cmd), update, subs)


def now(cmd: Now, reply: Reply) -> None:
    reply(cmd.value)


class Deferred:
    """A handler that holds replies until the test releases them."""

    def __init__(self):
        self.pending: list[tuple[object, Reply]] = []
        self.cancelled: list[object] = []

    def __call__(self, cmd: object, reply: Reply) -> Cancel:
        self.pending.append((cmd, reply))
        return lambda: self.cancelled.append(cmd)


class Manual:
    """A source whose live instances the test can fire."""

    def __init__(self):
        self.live: list[Reply] = []
        self.log: list[str] = []

    def __call__(self, sub: object, reply: Reply) -> Cancel:
        self.live.append(reply)
        self.log.append(f"start {sub}")

        def stop() -> None:
            self.live.remove(reply)
            self.log.append(f"stop {sub}")

        return stop


def count(_msg: object, n: int) -> tuple[int, object]:
    return n + 1, NONE


class DescribeOrdering:
    def it_queues_a_sync_reply_behind_the_current_message(self):
        trace: list[str] = []

        def update(m: object, n: int) -> tuple[int, object]:
            trace.append(f"update {m}")
            return (n + 1, Tag("got", Now(1))) if m == "go" else (n + 10, NONE)

        def subs(n: int) -> object:
            trace.append(f"subs {n}")
            return NONE

        def handler(c: Now, r: Reply) -> None:
            trace.append("handler")
            now(c, r)

        h = Loop(
            prog(0, update, subs),
            {Now: handler},
            {},
            render=lambda n, _: trace.append(f"render {n}"),
        )
        trace.clear()
        h.dispatch("go")
        assert trace == [
            "update go",
            "handler",
            "update Tagged(tag='got', value=1)",
            "subs 11",
            "render 11",
        ]

    def it_reconciles_and_renders_once_per_drain(self):
        trace: list[str] = []

        def update(
            m: Tagged, xs: tuple[object, ...]
        ) -> tuple[tuple[object, ...], object]:
            trace.append(f"update {m.value}")
            return (*xs, m.value), NONE

        cmd = batch(*(Tag("got", Now(v)) for v in (1, 2, 3)))

        def subs(_: object) -> object:
            trace.append("subs")
            return NONE

        Loop(
            prog((), update, subs, cmd),
            {Now: now},
            {},
            render=lambda xs, _: trace.append(f"render {xs}"),
        )
        assert trace == ["update 1", "update 2", "update 3", "subs", "render (1, 2, 3)"]

    def it_renders_once_per_outside_dispatch(self):
        renders: list[int] = []
        h = Loop(prog(0, count), {}, {}, render=lambda n, _: renders.append(n))
        for m in "abc":
            h.dispatch(m)
        assert renders == [0, 1, 2, 3]

    def it_processes_a_dispatch_from_render_after_render_returns(self):
        trace: list[str] = []

        def update(m: object, n: int) -> tuple[int, object]:
            trace.append(f"update {m}")
            return n + 1, NONE

        def render(n: int, dispatch: Reply) -> None:
            trace.append(f"render {n}")
            if n == 1:
                dispatch("from-render")
            trace.append(f"render {n} returns")

        h = Loop(prog(0, update), {}, {}, render=render)
        trace.clear()
        h.dispatch("go")
        assert trace == [
            *["update go", "render 1", "render 1 returns"],
            *["update from-render", "render 2", "render 2 returns"],
        ]

    def it_never_renders_the_model_from_before_a_reply_sent_during_start(self):
        renders: list[str] = []

        def eager(sub: Now, reply: Reply) -> Cancel:
            reply(sub.value)
            return lambda: None

        def update(m: Tagged, _: str) -> tuple[str, object]:
            return f"got {m.value}", NONE

        def subs(s: str) -> object:
            return Tag("got", Now(7)) if s == "idle" else NONE

        Loop(
            prog("idle", update, subs),
            {},
            {Now: eager},
            render=lambda s, _: renders.append(s),
        )
        assert renders == ["got 7"]

    def it_routes_a_reply_through_tags_innermost_first(self):
        msgs: list[object] = []

        def update(m: object, n: int) -> tuple[int, object]:
            msgs.append(m)
            return n, NONE

        Loop(prog(0, update, cmd=Tag("parent", Tag("child", Now("k")))), {Now: now}, {})
        assert msgs == [Tagged("parent", Tagged("child", "k"))]


def timer_loop(subs: Callable[[int], object]) -> tuple[Loop[int], Manual]:
    m = Manual()
    return Loop(prog(0, count, subs), {}, {Timer: m}), m


class DescribeIdentity:
    def it_stops_the_old_source_before_starting_the_new_one(self):
        h, m = timer_loop(lambda n: Timer(ms=n))
        h.dispatch("tick")
        assert m.log == [
            "start Timer(ms=0, id=1)",
            "stop Timer(ms=0, id=1)",
            "start Timer(ms=1, id=1)",
        ]

    def it_keeps_a_source_across_equal_values(self):
        h, m = timer_loop(lambda n: Timer(ms=10, id=datetime(2026, 1, 1)))
        h.dispatch("tick")
        assert m.log == ["start Timer(ms=10, id=datetime.datetime(2026, 1, 1, 0, 0))"]

    def it_distinguishes_values_json_conflated(self):
        assert Timer(1, id=datetime(2026, 1, 1)) != Timer(1, id=datetime(2026, 1, 2))
        assert Timer(1, id=frozenset({1})) != Timer(1, id=frozenset[int]())
        assert Timer(1, id=None) != Timer(1, id=math.nan)
        assert Timer(1, id=2**70) == Timer(1, id=2**70)

    def it_distinguishes_classes_with_the_same_fields(self):
        @dataclass(frozen=True)
        class Other:
            ms: float
            id: object = 1

        assert Timer(1) != Other(1)

    def it_conflates_numbers_python_considers_equal(self):
        assert {Timer(1): "a", Timer(True): "b", Timer(1.0): "c"} == {Timer(1): "c"}
        assert Timer(-0.0) == Timer(0)

    def it_restarts_a_nan_subscription_on_every_reconcile(self):
        h, m = timer_loop(lambda _: Timer(ms=float("nan")))
        h.dispatch("tick")
        assert m.log == [
            "start Timer(ms=nan, id=1)",
            "stop Timer(ms=nan, id=1)",
            "start Timer(ms=nan, id=1)",
        ]

    def it_restarts_an_identity_hashed_value_on_every_reconcile(self):
        class Plain:
            def __repr__(self):
                return "Plain()"

        h, m = timer_loop(lambda _: Timer(ms=1, id=Plain()))
        h.dispatch("tick")
        assert len(m.log) == 3, m.log

    def it_fail_stops_on_an_unhashable_field(self):
        m = Manual()
        h = Loop(
            prog(0, count, lambda n: Timer(ms=1) if n == 0 else Timer(ms=1, id=[n])),
            {},
            {Timer: m},
        )
        with pytest.raises(TypeError, match="unhashable type: 'list'"):
            h.dispatch("tick")
        assert m.log == ["start Timer(ms=1, id=1)", "stop Timer(ms=1, id=1)"]

    def it_gives_two_children_two_instances(self):
        m = Manual()
        msgs: list[object] = []

        def update(x: object, n: int) -> tuple[int, object]:
            msgs.append(x)
            return n, NONE

        Loop(
            prog(
                0,
                update,
                lambda _: batch(Tag("left", Keydown()), Tag("right", Keydown())),
            ),
            {},
            {Keydown: m},
        )
        for reply in list(m.live):
            reply("k")
        assert msgs == [Tagged("left", "k"), Tagged("right", "k")]

    def it_collapses_two_identical_tagged_subscriptions(self):
        m = Manual()
        item = Tag("item", Keydown())
        Loop(prog(0, count, lambda _: batch(item, item)), {}, {Keydown: m})
        assert len(m.live) == 1


class DescribeFailStop:
    def it_stops_on_a_throw_from_update_and_tears_everything_down(self):
        m, d = Manual(), Deferred()
        three = batch(*(Tag("got", Now(v)) for v in (1, "boom", 3)))

        def update(
            msg: object, xs: tuple[object, ...]
        ) -> tuple[tuple[object, ...], object]:
            match msg:
                case "go":
                    return xs, three
                case Tagged(value="boom"):
                    raise ValueError("boom")
                case Tagged(value=v):
                    return (*xs, v), NONE
                case _:
                    return (*xs, msg), NONE

        h = Loop(
            prog((), update, lambda _: Keydown(), Slow()),
            {Now: now, Slow: d},
            {Keydown: m},
        )
        with pytest.raises(ValueError, match="boom"):
            h.dispatch("go")
        assert h.model == (1,), "the last good model"
        assert isinstance(h.error, ValueError)
        assert (m.log[-1], d.cancelled, h.live, h.inflight) == (
            "stop Keydown()",
            [Slow()],
            {},
            set(),
        )
        h.dispatch("later")
        assert h.model == (1,), "3 and later are dropped, not stranded"

    def it_stops_on_a_throw_from_a_handler_after_the_model_advanced(self):
        performed: list[str] = []
        steps: list[Step[int]] = []

        def ok(_c: object, _r: Reply) -> None:
            performed.append("ok")

        def bad(_c: object, _r: Reply) -> None:
            raise RuntimeError("handler")

        update: Callable[[object, int], tuple[int, object]] = lambda m, n: (
            (n + 1, batch(Slow(), Now())) if m == "go" else (n, NONE)
        )
        h = Loop(
            prog(0, update),
            {Slow: bad, Now: ok},
            {},
            observe=steps.append,
        )
        with pytest.raises(RuntimeError, match="handler"):
            h.dispatch("go")
        assert (h.model, len(steps), performed) == (1, 1, [])

    def it_stops_sources_already_started_when_init_fails(self):
        m = Manual()
        with pytest.raises(LookupError, match="no interpreter for Slow"):
            Loop(prog(0, count, lambda _: batch(Keydown(), Slow())), {}, {Keydown: m})
        assert m.log == ["start Keydown()", "stop Keydown()"]


class DescribeConcurrency:
    def it_runs_handlers_written_with_asyncio_with_no_asyncio_in_the_core(self):
        async def go() -> tuple[Loop[int], list[asyncio.Task[None]]]:
            tasks: list[asyncio.Task[None]] = []

            async def work(cmd: Slow, reply: Reply) -> None:
                await asyncio.sleep(0.001 * cmd.n)
                reply(cmd.n)

            def handler(cmd: Slow, reply: Reply) -> Cancel:
                tasks.append(asyncio.create_task(work(cmd, reply)))
                return tasks[-1].cancel

            def update(m: Tagged | int, n: int) -> tuple[int, object]:
                return (n + 1, Slow(99)) if m == Tagged("got", 1) else (n, NONE)

            with Loop(
                prog(0, update, cmd=Tag("got", Slow(1))), {Slow: handler}, {}
            ) as h:
                await asyncio.sleep(0.05)
                assert (h.model, len(h.inflight)) == (1, 1)
            await asyncio.sleep(0)
            return h, tasks

        h, tasks = asyncio.run(go())
        assert [t.cancelled() for t in tasks] == [False, True]
        assert h.inflight == set()

    def it_rejects_a_reply_from_a_foreign_thread(self):
        d = Deferred()
        h = Loop(prog(0, count, cmd=Slow()), {Slow: d}, {})
        errors: list[BaseException] = []

        def reply_from_thread() -> None:
            try:
                d.pending[0][1]("late")
            except RuntimeError as e:
                errors.append(e)

        t = threading.Thread(target=reply_from_thread)
        t.start()
        t.join()
        assert [str(e) for e in errors] == [
            "called from a thread that does not own this loop"
        ]
        assert h.model == 0

    def it_accepts_a_thread_reply_marshalled_by_the_adapter(self):
        async def go() -> int:
            loop = asyncio.get_running_loop()
            done = asyncio.Event()

            def threaded(cmd: Slow, reply: Reply) -> None:
                def work() -> None:
                    loop.call_soon_threadsafe(reply, cmd.n)
                    loop.call_soon_threadsafe(done.set)

                threading.Thread(target=work).start()

            with Loop(
                prog(0, lambda m, n: (n + m, NONE), cmd=Slow(5)), {Slow: threaded}, {}
            ) as h:
                await done.wait()
                return h.model

        assert asyncio.run(go()) == 5


class DescribeSwallowing:
    def it_surfaces_an_update_bug_that_the_adapter_swallowed_on_exit(self):
        caught: list[BaseException] = []

        async def go() -> Loop[str]:
            async def fetch(reply: Reply) -> None:
                # The common idiom: the except is meant for the fetch, but it also
                # catches the throw from `update`, which runs inside `reply`.
                try:
                    await asyncio.sleep(0)
                    reply("data")
                except Exception as e:  # noqa: BLE001 -- the idiom under test
                    caught.append(e)
                    reply("fallback")

            def update(m: object, s: str) -> tuple[str, object]:
                if m == "data":
                    raise ValueError("bug in update")
                return s, NONE

            def handler(_: Slow, reply: Reply) -> None:
                asyncio.create_task(fetch(reply))

            with Loop(prog("start", update, cmd=Slow()), {Slow: handler}, {}) as h:
                await asyncio.sleep(0.01)
                assert (h.model, [str(e) for e in caught]) == (
                    "start",
                    ["bug in update"],
                )
            return h

        with pytest.raises(ValueError, match="bug in update"):
            asyncio.run(go())


class DescribeLifecycle:
    def it_cancels_a_command_that_never_replied_on_stop(self):
        d = Deferred()
        h = Loop(prog(0, count, cmd=Slow()), {Slow: d}, {})
        assert len(h.inflight) == 1
        h.stop()
        assert (d.cancelled, h.inflight) == ([Slow()], set())

    def it_does_not_track_a_sync_reply_that_also_returns_a_cancel(self):
        def both(cmd: Now, reply: Reply) -> Cancel:
            reply(cmd.value)
            return lambda: None

        assert Loop(prog(0, count, cmd=Now()), {Now: both}, {}).inflight == set()

    def it_never_tracks_a_handler_that_returns_no_cancel(self):
        assert (
            Loop(prog(0, count, cmd=Now()), {Now: lambda _c, _r: None}, {}).inflight
            == set()
        )

    def it_keeps_each_commands_reply_state_separate_within_a_batch(self):
        d = Deferred()
        msgs: list[object] = []

        def update(m: object, n: int) -> tuple[int, object]:
            msgs.append(m)
            return n, NONE

        h = Loop(
            prog(0, update, cmd=batch(Tag("a", Slow()), Tag("b", Slow()))),
            {Slow: d},
            {},
        )
        for _, reply in d.pending:
            reply(1)
        assert (msgs, h.inflight) == ([Tagged("a", 1), Tagged("b", 1)], set())

    def it_drops_a_second_reply(self):
        d = Deferred()
        msgs: list[object] = []

        def update(m: object, n: int) -> tuple[int, object]:
            msgs.append(m)
            return n, NONE

        h = Loop(prog(0, update, cmd=Tag("got", Slow())), {Slow: d}, {})
        d.pending[0][1](1)
        d.pending[0][1](2)
        assert (msgs, h.inflight) == ([Tagged("got", 1)], set())

    def it_drops_a_reply_from_a_stopped_subscription(self):
        m = Manual()
        msgs: list[object] = []

        def update(x: object, _: bool) -> tuple[bool, object]:
            msgs.append(x)
            return False, NONE

        h = Loop(
            prog(True, update, lambda on: Keydown() if on else NONE), {}, {Keydown: m}
        )
        [reply] = m.live
        h.dispatch("off")
        reply("late")
        assert msgs == ["off"]

    def it_stops_everything_on_exit_and_drops_late_replies(self):
        m, d = Manual(), Deferred()
        msgs: list[object] = []

        def update(x: object, n: int) -> tuple[int, object]:
            msgs.append(x)
            return n, NONE

        with Loop(
            prog(0, update, lambda _: Keydown(), Slow()), {Slow: d}, {Keydown: m}
        ) as h:
            [reply] = m.live
        reply("late")
        d.pending[0][1]("late")
        h.dispatch("late")
        assert (msgs, m.log[-1], d.cancelled) == ([], "stop Keydown()", [Slow()])

    def it_ends_the_drain_on_stop_from_render(self):
        seen: list[object] = []
        box: list[Loop[int]] = []

        def update(x: object, n: int) -> tuple[int, object]:
            seen.append(x)
            return n + 1, NONE

        def render(n: int, dispatch: Reply) -> None:
            if n == 1:
                dispatch("queued")
                box[0].stop()

        box.append(Loop(prog(0, update), {}, {}, render=render))
        box[0].dispatch("go")
        assert seen == ["go"]

    def it_shares_nothing_between_instances(self):
        a, b = Loop(prog(0, count), {}, {}), Loop(prog(0, count), {}, {})
        a.dispatch("x")
        assert (a.model, b.model) == (1, 0)


@dataclass(frozen=True)
class Counter:
    n: int = 0
    saved: int = 0


def counter_update(m: object, s: Counter) -> tuple[Counter, object]:
    match m:
        case "inc":
            return replace(s, n=s.n + 1), Tag("saved", Slow(s.n + 1))
        case Tagged("saved", int(v)):
            return replace(s, saved=v), NONE
        case _:
            return s, NONE


class DescribeObserve:
    def it_rebuilds_the_final_model_from_the_log_alone(self):
        d = Deferred()
        log: list[Step[Counter]] = []
        program = prog(Counter(), counter_update)
        h = Loop(program, {Slow: d}, {}, observe=log.append)
        h.dispatch("inc")
        h.dispatch("inc")
        d.pending[1][1](2)
        d.pending[0][1](1)  # out of order on purpose
        recorded: list[object] = pickle.loads(pickle.dumps([s.msg for s in log]))
        replayed = program.init[0]
        for msg in recorded:
            replayed = program.update(msg, replayed)[0]
        assert replayed == h.model == Counter(n=2, saved=1)
        assert log[0].cmd == Tag("saved", Slow(1)), "commands are logged as plain data"
