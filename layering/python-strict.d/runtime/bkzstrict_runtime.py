"""Make a strict layer's violations fail at import or call time. Scoped to modules named bkz.strict.* and bkz.bindings.*"""

import builtins
import importlib.abc
import importlib.machinery
import sys

STRICT_PREFIX = "bkz.strict."
BINDINGS_PREFIX = "bkz.bindings."
WITHHELD = ("open", "print", "input", "eval", "exec", "breakpoint", "compile")

# Stands in for importlib.metadata: which layer declares which. Untested against real metadata.
DECLARED = {
    "bkz.strict.a": {"bkz.bindings.time"},
    "bkz.strict.c": {"bkz.strict.a"},
}


def layer_of(module: str) -> str:
    return ".".join(module.split(".")[:3])


def withheld(name):
    def refuse(*args, **kwargs):
        raise PermissionError(f"builtin {name!r} is withheld from strict layers")

    return refuse


def guarded_import(importer: str):
    mine = layer_of(importer)

    def __import__(name, globals=None, locals=None, fromlist=(), level=0):
        if level == 0 and not mine.startswith(BINDINGS_PREFIX):
            if not name.startswith((STRICT_PREFIX, BINDINGS_PREFIX)) and name not in ("bkz", "bkz.strict", "bkz.bindings"):
                raise ImportError(f"{mine} is strict and may import only {STRICT_PREFIX}* and {BINDINGS_PREFIX}*, not {name!r}")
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
        if not module.__name__.startswith(BINDINGS_PREFIX):
            reduced.update({name: withheld(name) for name in WITHHELD})
        module.__dict__["__builtins__"] = reduced
        self.inner.exec_module(module)


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if not name.startswith((STRICT_PREFIX, BINDINGS_PREFIX)):
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path, target)
        if spec and spec.loader:
            spec.loader = Loader(spec.loader)
        return spec


sys.meta_path.insert(0, Finder())
