class Base:
    def __init__(self) -> None:
        self.modules: tuple[str, ...] = ()


class Sub(Base):
    def __init__(self) -> None:
        super().__init__()
        self.modules = ("a",)
