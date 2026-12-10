from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Literal, Optional, Union


ApiRefTypeKind = Literal["struct", "enum"]
ApiRefImplementation = Literal["done", "nope", "todo"]


@dataclass
class ApiRefField:
    name: str
    type: str
    desc: str


@dataclass
class ApiRefValue:
    name: str
    desc: str


@dataclass
class ApiRefType:
    type: ApiRefTypeKind
    name: str
    desc: str
    values: Optional[List[ApiRefValue]] = None
    fields: Optional[List[ApiRefField]] = None


@dataclass
class ApiRefError:
    id: str
    name: str
    desc: str
    fix: str
    payload: List[ApiRefField]


@dataclass
class ApiRefAction:
    id: str
    name: str
    desc: str
    impl: ApiRefImplementation
    args: List[ApiRefField]
    results: List[ApiRefField]


@dataclass
class ApiRefModule:
    id: str
    name: str
    actions: List[ApiRefAction]


@dataclass
class ApiRefData:
    version: str
    types: List[ApiRefType]
    errors: List[ApiRefError]
    modules: List[ApiRefModule]


def _object(value: Any, context: str) -> Dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{context} must be a JSON object")
    return value


def _string(value: Any, context: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{context} must be a string")
    return value


def _implementation(value: Any, context: str) -> ApiRefImplementation:
    implementation = _string(value, context)
    if implementation == "done":
        return "done"
    if implementation == "nope":
        return "nope"
    if implementation == "todo":
        return "todo"
    raise ValueError(f"{context} must be 'done', 'nope', or 'todo'")


def _list(value: Any, context: str) -> list:
    if not isinstance(value, list):
        raise ValueError(f"{context} must be a JSON array")
    return value


def _field(value: Any, context: str) -> ApiRefField:
    item = _object(value, context)
    return ApiRefField(
        name=_string(item.get("name"), f"{context}.name"),
        type=_string(item.get("type"), f"{context}.type"),
        desc=_string(item.get("desc", ""), f"{context}.desc"),
    )


def parse_api_ref_data(value: Any) -> ApiRefData:
    data = _object(value, "API reference")
    for key in ("version", "types", "errors", "modules"):
        if key not in data:
            raise ValueError(f"API reference is missing required field {key!r}")

    types = []
    for index, value in enumerate(_list(data["types"], "types")):
        context = f"types[{index}]"
        item = _object(value, context)
        api_type = _string(item.get("type"), f"{context}.type")
        if api_type not in ("struct", "enum"):
            raise ValueError(f"{context}.type must be 'struct' or 'enum'")
        fields = (
            [_field(field, f"{context}.fields[{i}]") for i, field in enumerate(
                _list(item["fields"], f"{context}.fields")
            )]
            if "fields" in item
            else None
        )
        values = None
        if "values" in item:
            values = []
            for value_index, enum_value in enumerate(
                _list(item["values"], f"{context}.values")
            ):
                enum_item = _object(enum_value, f"{context}.values[{value_index}]")
                values.append(
                    ApiRefValue(
                        name=_string(
                            enum_item.get("name"),
                            f"{context}.values[{value_index}].name",
                        ),
                        desc=_string(
                            enum_item.get("desc", ""),
                            f"{context}.values[{value_index}].desc",
                        ),
                    )
                )
        types.append(
            ApiRefType(
                type=api_type,
                name=_string(item.get("name"), f"{context}.name"),
                desc=_string(item.get("desc", ""), f"{context}.desc"),
                values=values,
                fields=fields,
            )
        )

    errors = []
    for index, value in enumerate(_list(data["errors"], "errors")):
        context = f"errors[{index}]"
        item = _object(value, context)
        errors.append(
            ApiRefError(
                id=_string(item.get("id"), f"{context}.id"),
                name=_string(item.get("name"), f"{context}.name"),
                desc=_string(item.get("desc", ""), f"{context}.desc"),
                fix=_string(item.get("fix", ""), f"{context}.fix"),
                payload=[
                    _field(field, f"{context}.payload[{field_index}]")
                    for field_index, field in enumerate(
                        _list(item.get("payload", []), f"{context}.payload")
                    )
                ],
            )
        )

    modules = []
    for index, value in enumerate(_list(data["modules"], "modules")):
        context = f"modules[{index}]"
        item = _object(value, context)
        actions = []
        for action_index, action_value in enumerate(
            _list(item.get("actions"), f"{context}.actions")
        ):
            action_context = f"{context}.actions[{action_index}]"
            action = _object(action_value, action_context)
            actions.append(
                ApiRefAction(
                    id=_string(action.get("id"), f"{action_context}.id"),
                    name=_string(action.get("name"), f"{action_context}.name"),
                    desc=_string(action.get("desc", ""), f"{action_context}.desc"),
                    impl=_implementation(
                        action.get("impl", "todo"), f"{action_context}.impl"
                    ),
                    args=[
                        _field(field, f"{action_context}.args[{field_index}]")
                        for field_index, field in enumerate(
                            _list(action.get("args"), f"{action_context}.args")
                        )
                    ],
                    results=[
                        _field(field, f"{action_context}.results[{field_index}]")
                        for field_index, field in enumerate(
                            _list(action.get("results"), f"{action_context}.results")
                        )
                    ],
                )
            )
        modules.append(
            ApiRefModule(
                id=_string(item.get("id"), f"{context}.id"),
                name=_string(item.get("name"), f"{context}.name"),
                actions=actions,
            )
        )

    return ApiRefData(
        version=_string(data["version"], "version"),
        types=types,
        errors=errors,
        modules=modules,
    )


def load_api_ref_file(file_path: Union[str, Path]) -> ApiRefData:
    path = Path(file_path).expanduser().resolve()
    with path.open("r", encoding="utf-8") as file:
        return parse_api_ref_data(json.load(file))


def save_api_ref_file(file_path: Union[str, Path], data: ApiRefData) -> None:
    path = Path(file_path).expanduser().resolve()
    raw_data = asdict(data)
    for api_type in raw_data["types"]:
        for optional_key in ("values", "fields"):
            if api_type[optional_key] is None:
                del api_type[optional_key]
    path.write_text(
        json.dumps(raw_data, indent=4, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
