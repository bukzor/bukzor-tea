"""Printing a result as result.json holds it."""
import json
from decimal import Decimal


def _plain(x):
    if isinstance(x, Decimal):
        return str(x)
    if hasattr(x, "isoformat"):
        return x.isoformat()
    raise TypeError(f"cannot print {type(x).__name__}")


def emit(result):
    """Print `result` as JSON, keys sorted, decimals and dates as strings."""
    print(json.dumps(result, indent=1, sort_keys=True, default=_plain))
