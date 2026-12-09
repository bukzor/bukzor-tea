def label(status: int) -> str:
    match status:
        case 1:
            return "waiting"
        case 2:
            return "on its way"
        case 3:
            return "arrived"
        case _:
            raise ValueError(status)


def can_cancel(status: int) -> bool:
    return status == 1
