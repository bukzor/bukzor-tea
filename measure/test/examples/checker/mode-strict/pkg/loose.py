def untyped(a, b):
    unused = 1
    return a + b


def ignored() -> int:
    return "x"  # pyright: ignore[reportReturnType]
