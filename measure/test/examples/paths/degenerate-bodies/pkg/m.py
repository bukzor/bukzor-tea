from collections.abc import Callable


def ellipsis() -> None: ...


def docstring() -> None:
    """Nothing else."""


def only_pass() -> None:
    pass


def one_return() -> int:
    return 1


def only_raise() -> None:
    raise NotImplementedError


def lambda_returned(a: bool) -> Callable[[], int]:
    return lambda: 1 if a else 2
