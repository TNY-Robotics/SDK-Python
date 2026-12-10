from __future__ import annotations

import re
from typing import Any, Callable, Dict

from .data_types import (
    ArrayOf,
    Bool,
    Byte,
    Char,
    CharArray,
    DataType,
    EnumDataType,
    Float32,
    Float64,
    Int8,
    Int16,
    Int32,
    StringType,
    UInt8,
    UInt16,
    UInt32,
)

_MISSING = object()
_PRIMITIVE_TYPES: Dict[str, Callable[..., DataType]] = {
    "uint8": UInt8,
    "uint16": UInt16,
    "uint32": UInt32,
    "int8": Int8,
    "int16": Int16,
    "int32": Int32,
    "float": Float32,
    "float32": Float32,
    "float64": Float64,
    "bool": Bool,
    "byte": Byte,
    "char": Char,
    "string": StringType,
}
_ARRAY_TYPE = re.compile(r"^([A-Za-z_]\w*(?:::[A-Za-z_]\w*)*)\[(\d*)\]$")


def _named_types() -> tuple[dict[str, type], dict[str, type]]:
    from ..custom_data_types import STRUCT_TYPES
    from ..types import ENUM_TYPES

    return STRUCT_TYPES, ENUM_TYPES


def _array_spec(type_name: str) -> tuple[str, int | None] | None:
    match = _ARRAY_TYPE.fullmatch(type_name)
    if match is None:
        return None
    base_type, count = match.groups()
    return base_type, int(count) if count else None


def make_data_type(type_name: str, value: Any = _MISSING) -> DataType:
    array_spec = _array_spec(type_name)
    if array_spec is not None:
        element_name, count = array_spec
        if element_name == "char":
            if count is None:
                raise ValueError("Variable-length char arrays are not supported")
            return CharArray(count, "" if value is _MISSING else value)
        if value is _MISSING:
            values = [default_value(element_name) for _ in range(count or 0)]
        else:
            if not isinstance(value, (list, tuple, bytes, bytearray)):
                raise TypeError(f"{type_name} requires a sequence")
            values = list(value)
        items = [make_data_type(element_name, item) for item in values]
        return ArrayOf(make_data_type(element_name), items, count)

    primitive_type = _PRIMITIVE_TYPES.get(type_name)
    if primitive_type is not None:
        return primitive_type() if value is _MISSING else primitive_type(value)

    struct_types, enum_types = _named_types()
    enum_type = enum_types.get(type_name)
    if enum_type is not None:
        return EnumDataType(enum_type, None if value is _MISSING else value)
    struct_type = struct_types.get(type_name)
    if struct_type is not None:
        return struct_type() if value is _MISSING else struct_type(value)
    raise ValueError(f"Unsupported API data type: {type_name}")


def default_value(type_name: str) -> Any:
    array_spec = _array_spec(type_name)
    if array_spec is not None:
        element_name, count = array_spec
        if element_name == "char":
            return ""
        if count is None:
            return []
        return [default_value(element_name) for _ in range(count)]

    primitive_type = _PRIMITIVE_TYPES.get(type_name)
    if primitive_type is not None:
        return primitive_type().value

    struct_types, enum_types = _named_types()
    enum_type = enum_types.get(type_name)
    if enum_type is not None:
        return enum_type(0)
    struct_type = struct_types.get(type_name)
    if struct_type is not None:
        return {
            field_name: default_value(field_type)
            for field_name, field_type in struct_type.FIELDS
        }
    raise ValueError(f"Unsupported API data type: {type_name}")
