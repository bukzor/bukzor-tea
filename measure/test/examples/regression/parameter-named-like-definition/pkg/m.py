from collections.abc import Callable


def gives(caused: object) -> None:
    print(caused)


class SyncPerformer:
    def __init__(self, gives: Callable[[object], None]) -> None:
        def asking(caused: object) -> None:
            gives(caused)

        self.asking = asking
