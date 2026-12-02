#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = ["jsonschema>=4.23"]
# ///
"""Check trace files against `trace.schema.json` and the spec's line rules.

usage: uv run spec/validate-trace.py TRACE.jsonl...

Prints `path:line: problem` for each fault and exits 1 if there is one. This
checks a trace's form only; whether its outputs are right is what a replay
checks.
"""

import json
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Never

from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).with_name("trace.schema.json")


def reject_number(literal: str) -> Never:
    raise ValueError(f"a number with a fraction, an exponent or no value: {literal}")


def line_problems(validator: Draft202012Validator, line: str) -> Iterator[str]:
    """The faults of one line, given without its newline."""
    try:
        record = json.loads(
            line, parse_float=reject_number, parse_constant=reject_number
        )
    except ValueError as error:
        yield f"not a JSON value of the trace format: {error}"
    else:
        for error in validator.iter_errors(record):
            yield f"{error.json_path}: {error.message}"


def trace_problems(
    validator: Draft202012Validator, text: str
) -> Iterator[tuple[int, str]]:
    """The faults of a whole trace, each with its 1-based line number."""
    *lines, rest = text.split("\n")
    if rest:
        yield len(lines) + 1, "the last line does not end with a newline"
        lines.append(rest)
    if not lines:
        yield 1, "a trace has at least one line"
    for number, line in enumerate(lines, start=1):
        for problem in line_problems(validator, line):
            yield number, problem


def main() -> int:
    validator = Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
    paths = [Path(arg) for arg in sys.argv[1:]]
    assert paths, __doc__
    faults = 0
    for path in paths:
        for number, problem in trace_problems(
            validator, path.read_text(encoding="utf-8")
        ):
            faults += 1
            print(f"{path}:{number}: {problem}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
