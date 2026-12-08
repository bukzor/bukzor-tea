def guarded(a: int) -> tuple[int, int]:
    if not a:
        raise ValueError(a)
    return a, a
