import sys


def by_platform() -> int:
    if sys.platform == "win32":
        return "windows"
    else:
        return "elsewhere"
