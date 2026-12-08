def nested(p: bool, q: bool) -> str:
    return "a" if p else ("b" if q else "c")


def statement(p: bool, q: bool) -> str:
    if p:
        return "a"
    elif q:
        return "b"
    else:
        return "c"
