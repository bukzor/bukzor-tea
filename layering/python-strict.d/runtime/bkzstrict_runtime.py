"""Make a strict layer's violations fail at import or call time. Scoped to modules named bkz.strict.*"""

import builtins
import importlib.abc
import importlib.machinery
import sys

PREFIX = "bkz.strict."
STDLIB_PREFIX = "bkz.strict.stdlib."
WITHHELD = ("open", "print", "input", "eval", "exec", "breakpoint", "compile")

# Stands in for importlib.metadata: which layer declares which. Untested against real metadata.
DECLARED = {
    "bkz.strict.a": {"bkz.strict.stdlib.time"},
    "bkz.strict.c": {"bkz.strict.a"},
}


def layer_of(module: str) -> str:
    parts = module.split(".")
    return ".".join(parts[:4] if module.startswith(STDLIB_PREFIX) else parts[:3])


def withheld(name):
    def refuse(*args, **kwargs):
        raise PermissionError(f"builtin {name!r} is withheld from strict layers")

    return refuse


def guarded_import(importer: str):
    mine = layer_of(importer)

    def __import__(name, globals=None, locals=None, fromlist=(), level=0):
        if level == 0 and not mine.startswith(STDLIB_PREFIX[:-1]):
            if not name.startswith(PREFIX) and name not in ("bkz", "bkz.strict"):
                raise ImportError(f"{mine} is strict and may import only {PREFIX}*, not {name!r}")
            theirs = layer_of(name)
            if theirs != mine and theirs not in DECLARED.get(mine, ()):
                raise ImportError(f"{mine} does not declare {theirs}")
        return builtins.__import__(name, globals, locals, fromlist, level)

    return __import__


class Loader(importlib.abc.Loader):
    def __init__(self, inner):
        self.inner = inner

    def create_module(self, spec):
        return self.inner.create_module(spec)

    def exec_module(self, module):
        reduced = dict(vars(builtins))
        reduced["__import__"] = guarded_import(module.__name__)
        if not module.__name__.startswith(STDLIB_PREFIX):
            reduced.update({name: withheld(name) for name in WITHHELD})
        module.__dict__["__builtins__"] = reduced
        self.inner.exec_module(module)


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if not name.startswith(PREFIX):
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path, target)
        if spec and spec.loader:
            spec.loader = Loader(spec.loader)
        return spec


sys.meta_path.insert(0, Finder())
