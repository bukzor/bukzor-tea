def skip(xs: list[int], b: bool) -> None:
    for x in xs:
        if x:
            continue
        if b:
            print(x)


def stop(a: bool, b: bool, c: bool) -> None:
    while a:
        if b:
            break
        if c:
            print("c")
