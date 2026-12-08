def ready() -> bool:
    return True


def poll(b: bool) -> int:
    while True:
        if ready():
            return 1
    if b:
        print("never")
    else:
        print("never either")


def poll_alone() -> int:
    while True:
        if ready():
            return 1
