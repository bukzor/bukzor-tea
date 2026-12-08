def split(a: int, b: int) -> None:
    try:
        raise KeyError
    except KeyError:
        pass
    if a == 1:
        print("a1")
    elif a == 2:
        print("a2")
    else:
        print("a3")
    if b == 1:
        print("b1")
    elif b == 2:
        print("b2")
    else:
        print("b3")


def without(a: int, b: int) -> None:
    print("tried")
    if a == 1:
        print("a1")
    elif a == 2:
        print("a2")
    else:
        print("a3")
    if b == 1:
        print("b1")
    elif b == 2:
        print("b2")
    else:
        print("b3")
