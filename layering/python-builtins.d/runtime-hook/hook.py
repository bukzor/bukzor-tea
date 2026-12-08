"""Run a layer's modules with a reduced __builtins__; everything else is untouched."""
import builtins, importlib.abc, importlib.machinery, sys

WITHHELD = ("open", "print", "input", "eval", "exec", "breakpoint", "compile")

def _withheld(name):
    def refuse(*a, **k):
        raise PermissionError(f"builtin {name!r} is withheld from layers; request it instead")
    refuse.__name__ = name
    return refuse

REDUCED = dict(vars(builtins))
for n in WITHHELD:
    REDUCED[n] = _withheld(n)

class _Loader(importlib.abc.Loader):
    def __init__(self, inner): self.inner = inner
    def create_module(self, spec): return self.inner.create_module(spec)
    def exec_module(self, module):
        module.__dict__["__builtins__"] = REDUCED
        self.inner.exec_module(module)

class Finder(importlib.abc.MetaPathFinder):
    def __init__(self, is_layer): self.is_layer = is_layer
    def find_spec(self, name, path, target=None):
        if not self.is_layer(name): return None
        spec = importlib.machinery.PathFinder.find_spec(name, path, target)
        if spec and spec.loader: spec.loader = _Loader(spec.loader)
        return spec

def install(is_layer): sys.meta_path.insert(0, Finder(is_layer))
