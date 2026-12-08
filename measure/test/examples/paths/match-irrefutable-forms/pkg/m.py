def or_wildcard(a: int) -> None:
    match a:
        case 1:
            print("one")
        case 2 | _:
            print("other")


def named_wildcard(a: int) -> None:
    match a:
        case 1:
            print("one")
        case _ as other:
            print(other)


def bare_wildcard(a: int) -> None:
    match a:
        case 1:
            print("one")
        case _:
            print("other")
