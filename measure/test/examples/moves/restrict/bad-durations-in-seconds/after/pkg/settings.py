from collections.abc import Mapping


def seconds(text: str) -> int:
    """A duration in seconds, such as `30s`."""
    return int(text.removesuffix("s"))


def timeout(config: Mapping[str, str]) -> int:
    return seconds(config["timeout"])


def retry_delay(config: Mapping[str, str]) -> int:
    text = config["retry_delay"]
    if text.endswith("m"):
        return int(text[:-1]) * 60
    elif text.endswith("h"):
        return int(text[:-1]) * 3600
    else:
        return seconds(text)


def session_lifetime(config: Mapping[str, str]) -> int:
    text = config["session_lifetime"]
    if text.endswith("m"):
        return int(text[:-1]) * 60
    elif text.endswith("h"):
        return int(text[:-1]) * 3600
    else:
        return seconds(text)
