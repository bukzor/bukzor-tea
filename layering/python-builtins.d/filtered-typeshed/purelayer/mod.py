def cheat() -> str:
    return open("/etc/hostname").read()


def fine(xs: list[int]) -> int:
    return len(xs) + sum(xs)
