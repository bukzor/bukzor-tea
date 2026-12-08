def guarded_wildcard(a: int, b: bool) -> None:
    match a:
        case 1:
            print("one")
        case _ if b:
            print("b")


def capture(a: int) -> None:
    match a:
        case 1:
            print("one")
        case other:
            print(other)


def or_pattern(a: int) -> None:
    match a:
        case 1 | 2:
            print("small")


def guard_with_branch(a: int, b: bool) -> None:
    match a:
        case 1 if (b if a else not b):
            print("one")
        case _:
            print("other")
