def cheat() -> str:
    return open("/etc/hostname").read()
def cheat2() -> None:
    print("hi")
def fine(xs: list[int]) -> int:
    return len(xs) + sum(xs)
