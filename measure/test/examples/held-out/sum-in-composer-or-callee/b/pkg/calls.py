def usage(minutes: int) -> int:
    if minutes > 100:
        return 300
    else:
        return minutes * 3


def connection(zone: int) -> int:
    if zone > 1:
        return 50
    else:
        return 10


def charge(minutes: int, zone: int) -> int:
    return usage(minutes) + connection(zone)
