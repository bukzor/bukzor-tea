"""The builtins a layer may not call. One definition, read by the type checker and the import hook."""
from typing import Never
from warnings import deprecated

__all__ = ["open", "print"]

@deprecated("builtin 'open' is withheld from layers; request it instead")
def open(*args: object, **kwargs: object) -> Never:
    raise PermissionError("builtin 'open' is withheld from layers; request it instead")

@deprecated("builtin 'print' is withheld from layers; request it instead")
def print(*args: object, **kwargs: object) -> Never:
    raise PermissionError("builtin 'print' is withheld from layers; request it instead")
