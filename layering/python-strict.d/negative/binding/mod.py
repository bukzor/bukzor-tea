import time


def struct(t: float) -> time.struct_time:
    return time.gmtime(t)
