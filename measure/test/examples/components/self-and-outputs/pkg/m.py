class C:
    def __init__(self) -> None:
        self.a = 0
        self.b = 0

    def update(self, x: int, y: int) -> None:
        self.a = x if x else 1
        self.b = y if y else 1

    def pair(self, x: int, y: int) -> tuple[int, int]:
        return (x if x else 1), (y if y else 1)

    def starred(self, x: list[int], y: int) -> tuple[int, ...]:
        return *x, (y if y else 1)
