def last_positive(xs: list[int]) -> int:
    _ = [(hit := x) for x in xs if x > 0]
    return hit


def by_loop(xs: list[int]) -> int:
    hit = 0
    for x in xs:
        if x > 0:
            hit = x
    return hit
