import builtins, importlib.abc, importlib.machinery, pathlib, sys
from . import withheld

REDUCED = dict(vars(builtins)) | {n: getattr(withheld, n) for n in withheld.__all__}

class _Loader(importlib.abc.Loader):
    def __init__(self, inner): self.inner = inner
    def create_module(self, spec): return self.inner.create_module(spec)
    def exec_module(self, module):
        module.__dict__["__builtins__"] = REDUCED
        self.inner.exec_module(module)

class Finder(importlib.abc.MetaPathFinder):
    """A package is a layer exactly when it ships the stub the type checker reads."""
    def find_spec(self, name, path, target=None):
        spec = importlib.machinery.PathFinder.find_spec(name, path, target)
        if not (spec and spec.loader and spec.origin): return None
        top = sys.modules.get(name.split(".")[0])
        here = pathlib.Path(spec.origin).parent if "." not in name else pathlib.Path(top.__file__).parent
        if not (here / "__builtins__.pyi").exists(): return None
        spec.loader = _Loader(spec.loader)
        return spec

def install(): sys.meta_path.insert(0, Finder())
