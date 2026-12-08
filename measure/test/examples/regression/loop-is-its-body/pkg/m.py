def drain(xs: list[int], ys: list[int]) -> None:
    for x in xs:
        if x:
            print(x)
    for y in ys:
        if y:
            print(y)


def nested(xss: list[list[int]]) -> None:
    for xs in xss:
        for x in xs:
            for _ in range(x):
                if x:
                    print(x)
