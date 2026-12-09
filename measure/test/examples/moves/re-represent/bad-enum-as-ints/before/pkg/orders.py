from enum import Enum


class Status(Enum):
    PENDING = 1
    SHIPPED = 2
    DELIVERED = 3


def label(status: Status) -> str:
    match status:
        case Status.PENDING:
            return "waiting"
        case Status.SHIPPED:
            return "on its way"
        case Status.DELIVERED:
            return "arrived"


def can_cancel(status: Status) -> bool:
    return status is Status.PENDING
