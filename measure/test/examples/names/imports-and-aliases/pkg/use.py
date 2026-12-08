import pkg.core.machine as machine_module
from pkg import Machine

from . import alias
from .core import machine
from .core.machine import Alias


def through_package() -> Machine:
    return Machine()


def through_module_alias() -> machine_module.Machine:
    return machine_module.Machine()


def through_from_module() -> None:
    machine.Machine().run()


def through_assigned_alias() -> object:
    return alias.Shortcut


def through_type_alias(x: Alias) -> Alias:
    return x
