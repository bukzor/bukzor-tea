def nested_comprehension(xss: list[list[int]], p: bool) -> list[int]:
    return [y for xs in xss if p for y in xs if y]


def nested_loop(xss: list[list[int]], p: bool) -> list[int]:
    out: list[int] = []
    for xs in xss:
        if p:
            for y in xs:
                if y:
                    out.append(y)
    return out


def dict_comprehension(xs: list[int], a: bool, b: bool) -> dict[int, int]:
    return {(x if a else -x): (x if b else 0) for x in xs}


def dict_loop(xs: list[int], a: bool, b: bool) -> dict[int, int]:
    out: dict[int, int] = {}
    for x in xs:
        out[x if a else -x] = x if b else 0
    return out


def search_comprehension(xs: list[int]) -> int | None:
    return next((x for x in xs if x > 1), None)


def search_loop(xs: list[int]) -> int | None:
    for x in xs:
        if x > 1:
            return x
    return None
