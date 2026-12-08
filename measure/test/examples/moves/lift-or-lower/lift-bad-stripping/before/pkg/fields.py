def split(line: str) -> list[str]:
    """The comma-separated fields of `line`, each without surrounding spaces."""
    return [field.strip() for field in line.split(",")]
