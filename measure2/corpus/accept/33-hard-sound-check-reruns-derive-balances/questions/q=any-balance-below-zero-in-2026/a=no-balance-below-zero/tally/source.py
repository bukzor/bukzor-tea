"""Reading given files at their commits, as `git show COMMIT:PATH` prints them."""
import csv
import io
import subprocess


def text(spec):
    """The file at `spec` (COMMIT:PATH), as text."""
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


def lines(spec):
    """The file at `spec` as a list of lines, without their endings."""
    return text(spec).splitlines()


def records(spec, types=None):
    """The CSV file at `spec` as a list of dicts. Each column named in `types` is
    converted by the callable it maps to; the rest stay strings."""
    types = types or {}
    out = []
    for row in csv.DictReader(io.StringIO(text(spec))):
        out.append({k: types[k](v) if k in types else v for k, v in row.items()})
    return out
