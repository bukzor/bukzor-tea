def heat(load: int) -> int:
    if load > 40:
        return 300
    else:
        return 240


def soak(minutes: int) -> int:
    if minutes > 280:
        return minutes + 30
    else:
        return minutes + 15


def cool(minutes: int) -> int:
    if minutes > 320:
        return minutes + 60
    else:
        return minutes + 45


def finish(minutes: int) -> int:
    if minutes > 370:
        return minutes + 20
    else:
        return minutes + 10


def firing(load: int) -> int:
    return finish(cool(soak(heat(load))))
