"""Order statistics, counting and grouping."""
import math
from collections import Counter, defaultdict


def nearest_rank(values, p):
    """The nearest-rank `p` quantile (0 < p <= 1) of `values`."""
    ordered = sorted(values)
    return ordered[max(1, math.ceil(p * len(ordered))) - 1]


def count_by(rows, key):
    """How many rows have each value of `key(row)`."""
    return Counter(key(r) for r in rows)


def sum_by(rows, key, value):
    """The sum of `value(row)` over the rows with each value of `key(row)`."""
    out = defaultdict(int)
    for r in rows:
        out[key(r)] += value(r)
    return dict(out)


def top(counts):
    """The key with the largest count; the least such key on a tie."""
    return max(sorted(counts), key=lambda k: counts[k])
