class A:
    def __init__(self) -> None:
        self.name = "a"

    def greet(self) -> str:
        return "a"


class B(A):
    pass


class C(A):
    def greet(self) -> str:
        return "c"


class D(B, C):
    def __init__(self) -> None:
        super().__init__()

    def part(self) -> str:
        return self.greet()
