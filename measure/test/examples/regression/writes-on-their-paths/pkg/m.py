class C:
    def __init__(self) -> None:
        self.x = 0

    def update(self, a: int) -> None:
        if a > 1:
            print("big")
        if not a:
            return
        self.x = a
