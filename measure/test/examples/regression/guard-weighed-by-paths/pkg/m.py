def first(a: int) -> int:
    if not a:
        raise ValueError(a)
    return a


def after_a_branch(a: int, b: bool) -> int:
    x = 0
    if a:
        x = 1
    if b:
        raise ValueError(x)
    return x
