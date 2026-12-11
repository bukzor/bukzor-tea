def usage(minutes: int) -> int:
    if minutes > 100:
        return 300
    else:
        return minutes * 3


def with_connection(amount: int, zone: int) -> int:
    if zone > 1:
        return amount + 50
    else:
        return amount + 10


def charge(minutes: int, zone: int) -> int:
    return with_connection(usage(minutes), zone)
