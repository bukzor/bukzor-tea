from dataclasses import replace

import pytest

from adapters import Clock, FakeGpu, Scene, gpu_owner
from program2 import Hue, Model, Msg, program, update
from tea import Loop


class Bug(Exception):
    pass


def buggy_update(msg: Msg, model: Model):
    if msg == Hue(-1):
        raise Bug("update")
    return update(msg, model)


class DescribeOwnedDevice:
    def it_draws_once_per_frame_message(self):
        gpu, clock = FakeGpu(), Clock()
        draw, device = gpu_owner(gpu)
        with Loop(program, draw, device | clock.sources) as loop:
            gpu.grant()
            clock.tick(1000)
            loop.dispatch(Hue(3))
            loop.dispatch(Hue(4))
            clock.tick(2000)
            assert gpu.devices[0].draws == [Scene(1.0, 0), Scene(2.0, 4)]

    def it_destroys_the_device_on_stop(self):
        gpu, clock = FakeGpu(), Clock()
        draw, device = gpu_owner(gpu)
        with Loop(program, draw, device | clock.sources):
            gpu.grant()
            assert gpu.live() == 1
        assert gpu.live() == 0

    def it_destroys_the_device_on_fail_stop(self):
        gpu, clock = FakeGpu(), Clock()
        draw, device = gpu_owner(gpu)
        loop = Loop(replace(program, update=buggy_update), draw, device | clock.sources)
        gpu.grant()
        with pytest.raises(Bug):
            loop.dispatch(Hue(-1))
        assert (loop.stopped, gpu.live(), clock.listeners) == (True, 0, [])

    def it_destroys_a_device_that_arrives_after_stop(self):
        gpu, clock = FakeGpu(), Clock()
        draw, device = gpu_owner(gpu)
        with Loop(program, draw, device | clock.sources):
            pass
        gpu.grant()
        assert (len(gpu.devices), gpu.live()) == (1, 0)
