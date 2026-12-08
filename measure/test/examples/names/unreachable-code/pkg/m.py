import sys

LIMIT = 1


def after_return() -> int:
    return 0
    return LIMIT


if sys.version_info < (3, 14):

    def for_older_python() -> int:
        return LIMIT
