"""The JSON Schemas in `schema/`, one per kind of record, as validators."""

from __future__ import annotations

from collections.abc import Mapping
from functools import cache
from pathlib import Path

import jsonschema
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


@cache
def validator(schema: str) -> jsonschema.Draft202012Validator:
    contents = registry().contents(f"{schema}.jsonschema.yaml")
    assert isinstance(contents, Mapping), schema
    return jsonschema.Draft202012Validator(contents, registry=registry())
