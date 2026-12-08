def outer(a: int) -> str:
    def inner() -> str:
        if a == 1:
            return "one"
        elif a == 2:
            return "two"
        else:
            return "many"

    return inner()


def flat(a: int) -> str:
    if a == 1:
        return "one"
    elif a == 2:
        return "two"
    else:
        return "many"
