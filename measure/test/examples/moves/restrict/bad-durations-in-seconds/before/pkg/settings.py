from collections.abc import Mapping

UNITS = {"s": 1, "m": 60, "h": 3600}


def seconds(text: str) -> int:
    """A duration such as `30s`, `5m` or `2h`, in seconds."""
    number, unit = text[:-1], text[-1]
    return int(number) * UNITS[unit]


def timeout(config: Mapping[str, str]) -> int:
    return seconds(config["timeout"])


def retry_delay(config: Mapping[str, str]) -> int:
    return seconds(config["retry_delay"])


def session_lifetime(config: Mapping[str, str]) -> int:
    return seconds(config["session_lifetime"])
