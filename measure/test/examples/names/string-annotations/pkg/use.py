from typing import TYPE_CHECKING

from .model import Model

if TYPE_CHECKING:
    from .model import Model as Checked


def bare(x: Model) -> Model:
    return x


def quoted(x: "Model") -> "Model":
    return x


def checking_only(x: "Checked") -> "Checked":
    return x
