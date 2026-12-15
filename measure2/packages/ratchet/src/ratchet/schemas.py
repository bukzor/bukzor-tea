"""The JSON Schemas in `schema/`, one per kind of record, as validators."""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import Any
from functools import cache
from pathlib import Path

import jsonschema
from jsonschema import validators
import yaml
from referencing import Registry, Resource
from referencing.jsonschema import Schema, SchemaRegistry

SCHEMAS = Path(__file__).parent / "schema"


@cache
def registry() -> SchemaRegistry:
    resources = [
        (path.name, Resource[Schema].from_contents(yaml.safe_load(path.read_text())))
        for path in SCHEMAS.glob("*.jsonschema.yaml")
    ]
    return Registry[Schema]().with_resources(resources)


def finite(
    checker: jsonschema.TypeChecker, instance: Any
) -> bool:  # pyright: ignore[reportAny, reportExplicitAny]
    """A JSON number: YAML's `.inf` and `.nan` are none, though every bound admits `.nan`."""
    base = jsonschema.Draft202012Validator.TYPE_CHECKER
    return base.is_type(instance, "number") and math.isfinite(
        instance
    )  # pyright: ignore[reportAny]


# Draft 2020-12, its `number` (and so `integer`) finite.
Validator = validators.extend(
    jsonschema.Draft202012Validator,
    type_checker=jsonschema.Draft202012Validator.TYPE_CHECKER.redefine("number", finite),
)


@cache
def validator(schema: str) -> jsonschema.Draft202012Validator:
    contents = registry().contents(f"{schema}.jsonschema.yaml")
    assert isinstance(contents, Mapping), schema
    return Validator(contents, registry=registry())  # pyright: ignore[reportReturnType]
