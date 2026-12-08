COUNT = 0


def bump(a: bool) -> int:
    global COUNT
    if a:
        COUNT += 1
    return COUNT if COUNT > 3 else 0
