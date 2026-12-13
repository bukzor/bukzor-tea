__all__ = ["late_fee", "replacement", "penalty"]


def late_fee(days: int) -> float:
    if days > 14:
        return 2.5
    else:
        return 0.5


def replacement(pages: int) -> float:
    if pages > 300:
        return 20.0
    else:
        return 12.0


def penalty(days: int, pages: int) -> float:
    return late_fee(days) + replacement(pages)
