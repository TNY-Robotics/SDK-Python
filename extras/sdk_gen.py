#!/usr/bin/env python3
"""Generate the TNY-360 Python SDK from the firmware API reference."""

from __future__ import annotations

import argparse
import keyword
import re
import sys
from pathlib import Path
from typing import Dict, Optional, Sequence, Set, Tuple

if __package__:
    from .api_ref import ApiRefData, ApiRefModule, load_api_ref_file
else:
    from api_ref import ApiRefData, ApiRefModule, load_api_ref_file


AUTOGEN = "# Auto-generated from api_ref.json. Do not edit.\n"
JOINT_ID_MEMBERS = (
    "FrontLeftHipRoll",
    "FrontLeftHipPitch",
    "FrontLeftKneePitch",
    "BackLeftHipRoll",
    "BackLeftHipPitch",
    "BackLeftKneePitch",
    "BackRightHipRoll",
    "BackRightHipPitch",
    "BackRightKneePitch",
    "FrontRightHipRoll",
    "FrontRightHipPitch",
    "FrontRightKneePitch",
    "EarLeft",
    "EarRight",
)
PRIMITIVE_HINTS = {
    "uint8": "int",
    "uint16": "int",
    "uint32": "int",
    "int8": "int",
    "int16": "int",
    "int32": "int",
    "float": "float",
    "float32": "float",
    "float64": "float",
    "bool": "bool",
    "byte": "int",
    "char": "str",
    "string": "str",
}
ARRAY_PATTERN = re.compile(r"^([A-Za-z_]\w*(?:::[A-Za-z_]\w*)*)\[(\d*)\]$")
MODULE_CLASS_OVERRIDES = {
    "i2c": "I2CModule",
    "imu": "IMUModule",
    "wifi": "WiFiModule",
}


def _literal(value: str) -> str:
    return repr(value)


def _type_name(name: str) -> str:
    return name.replace("::", "_")


def _array_type(type_name: str) -> Optional[Tuple[str, Optional[int]]]:
    match = ARRAY_PATTERN.fullmatch(type_name)
    if match is None:
        return None
    base_name, count = match.groups()
    return base_name, int(count) if count else None


def _snake_case(name: str) -> str:
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    name = re.sub(r"[^A-Za-z0-9_]", "_", name)
    result = re.sub(r"_+", "_", name).strip("_").lower()
    return result + "_" if keyword.iskeyword(result) else result


def _pascal_case(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("_"))


def _identifier(name: str, context: str) -> None:
    if not name.isidentifier() or keyword.iskeyword(name):
        raise ValueError(f"{context} {name!r} is not a valid Python identifier")


def _enum_member_name(name: str) -> str:
    return name + "_" if keyword.iskeyword(name) else name


def _parse_id(value: str, context: str, max_value: int) -> int:
    try:
        parsed = int(value, 0)
    except ValueError as error:
        raise ValueError(f"{context} has invalid ID {value!r}") from error
    if not 0 <= parsed <= max_value:
        raise ValueError(f"{context} ID {value!r} is outside the supported range")
    return parsed


def _known_type(type_name: str, names: Set[str]) -> bool:
    array = _array_type(type_name)
    if array is not None:
        base_name, count = array
        if count == 0:
            return False
        if base_name == "char":
            return count is not None
        return _known_type(base_name, names)
    return type_name in PRIMITIVE_HINTS or type_name in names


def _comment(text: str, indent: str = "    ") -> str:
    return "".join(f"{indent}# {line}\n" for line in text.splitlines())


def _type_hint(type_name: str, name_map: Dict[str, str]) -> str:
    array = _array_type(type_name)
    if array is not None:
        base_name, count = array
        if base_name == "char" and count is not None:
            return "str"
        return f"List[{_type_hint(base_name, name_map)}]"
    return PRIMITIVE_HINTS.get(type_name, name_map.get(type_name, "Any"))


def _validate_api(api_ref: ApiRefData) -> None:
    if not re.fullmatch(r"\d+\.\d+\.\d+", api_ref.version):
        raise ValueError(f"Invalid API version {api_ref.version!r}")

    type_names = set()
    for api_type in api_ref.types:
        sanitized = _type_name(api_type.name)
        _identifier(sanitized, "API type")
        if sanitized in type_names:
            raise ValueError(f"API types collide after namespace conversion: {sanitized}")
        type_names.add(sanitized)
        if api_type.type == "enum":
            if api_type.values is None or api_type.fields is not None:
                raise ValueError(f"Enum {api_type.name!r} must define values only")
            value_names = set()
            for value in api_type.values:
                member_name = _enum_member_name(value.name)
                _identifier(member_name, f"Enum value in {api_type.name}")
                if member_name in value_names:
                    raise ValueError(f"Duplicate enum value {member_name!r} in {api_type.name}")
                value_names.add(member_name)
        elif api_type.type == "struct":
            if api_type.fields is None or api_type.values is not None:
                raise ValueError(f"Struct {api_type.name!r} must define fields only")
            field_names = set()
            for field in api_type.fields:
                _identifier(field.name, f"Field in {api_type.name}")
                if field.name in field_names:
                    raise ValueError(f"Duplicate field {field.name!r} in {api_type.name}")
                field_names.add(field.name)
        else:
            raise ValueError(f"Unsupported API type kind {api_type.type!r}")

    known_names = {api_type.name for api_type in api_ref.types}
    for api_type in api_ref.types:
        for field in api_type.fields or ():
            if not _known_type(field.type, known_names):
                raise ValueError(f"Unsupported type {field.type!r} in {api_type.name}.{field.name}")

    module_names = set()
    module_classes = set()
    for module in api_ref.modules:
        _identifier(module.name, "API module")
        if module.name in ("__init__", "index", "_generated_modules"):
            raise ValueError(f"API module name {module.name!r} is reserved")
        if module.name in module_names:
            raise ValueError(f"Duplicate API module {module.name!r}")
        module_names.add(module.name)
        class_name = MODULE_CLASS_OVERRIDES.get(
            module.name, "".join(part.capitalize() for part in module.name.split("_")) + "Module"
        )
        if class_name in module_classes:
            raise ValueError(f"Generated module classes collide: {class_name}")
        module_classes.add(class_name)
        _parse_id(module.id, f"Module {module.name}", 0xFF)
        action_names = set()
        action_ids = set()
        for action in module.actions:
            if action.impl not in ("done", "nope", "todo"):
                raise ValueError(
                    f"Invalid implementation status {action.impl!r} in {module.name}.{action.name}"
                )
            method_name = _snake_case(action.name)
            _identifier(method_name, f"Action in {module.name}")
            if method_name in action_names:
                raise ValueError(f"Duplicate Python method {method_name!r} in {module.name}")
            action_names.add(method_name)
            action_id = _parse_id(action.id, f"Action {module.name}.{action.name}", 0xFF)
            if action_id in action_ids:
                raise ValueError(f"Duplicate action ID {action.id!r} in {module.name}")
            action_ids.add(action_id)
            for argument in action.args + action.results:
                _identifier(argument.name, f"Argument/result in {module.name}.{action.name}")
                if not _known_type(argument.type, known_names):
                    raise ValueError(
                        f"Unsupported type {argument.type!r} in {module.name}.{action.name}"
                    )

    error_ids = set()
    for error in api_ref.errors:
        error_id = _parse_id(error.id, f"Error {error.name}", 0xFFFFFFFF)
        if error_id in error_ids:
            raise ValueError(f"Duplicate error ID {error.id!r}")
        error_ids.add(error_id)
        for payload_field in error.payload:
            if not _known_type(payload_field.type, known_names):
                raise ValueError(
                    f"Unsupported type {payload_field.type!r} in error {error.name}"
                )


def _generate_types(api_ref: ApiRefData) -> str:
    name_map = {api_type.name: _type_name(api_type.name) for api_type in api_ref.types}
    lines = [
        AUTOGEN,
        "from __future__ import annotations\n\n",
        "from enum import IntEnum\n",
        "from dataclasses import dataclass\n",
        "from typing import List\n\n",
        "from .core.models import StructModel\n\n\n",
    ]
    for api_type in api_ref.types:
        class_name = name_map[api_type.name]
        is_struct = api_type.type == "struct"
        if is_struct:
            lines.append("@dataclass(frozen=True, eq=False)\n")
        lines.append(
            f"class {class_name}("
            f"{'IntEnum' if api_type.type == 'enum' else 'StructModel'}"
            "):\n"
        )
        if api_type.desc:
            lines.append(f"    {_literal(api_type.desc)}\n")
        if api_type.type == "enum":
            for index, value in enumerate(api_type.values or ()):
                if value.desc:
                    lines.append(_comment(value.desc))
                lines.append(f"    {_enum_member_name(value.name)} = {index}\n")
        else:
            for field in api_type.fields or ():
                if field.desc:
                    lines.append(_comment(field.desc))
                lines.append(f"    {field.name}: {_type_hint(field.type, name_map)}\n")
        if api_type.type == "enum" and not api_type.values:
            lines.append("    pass\n")
        if api_type.type == "struct" and not api_type.fields:
            lines.append("    pass\n")
        lines.append("\n\n")

    lines.append("class JointId(IntEnum):\n")
    lines.append('    "IDs of the TNY-360 joints."\n')
    for joint_id, member in enumerate(JOINT_ID_MEMBERS):
        lines.append(f"    {member} = {joint_id}\n")
    lines.append("\n\n")

    enum_types = [api_type for api_type in api_ref.types if api_type.type == "enum"]
    lines.append("ENUM_TYPES = {\n")
    for api_type in enum_types:
        lines.append(f"    {_literal(api_type.name)}: {name_map[api_type.name]},\n")
    lines.append("    'JointId': JointId,\n")
    lines.append("}\n\n")
    lines.append("__all__ = [\n")
    for api_type in api_ref.types:
        lines.append(f"    {_literal(name_map[api_type.name])},\n")
    lines.append("    'JointId',\n")
    lines.append("]\n")
    return "".join(lines)


def _generate_custom_data_types(api_ref: ApiRefData) -> str:
    structs = [api_type for api_type in api_ref.types if api_type.type == "struct"]
    lines = [
        AUTOGEN,
        "from __future__ import annotations\n\n",
        "from typing import Tuple\n\n",
        "from .core.data_types import StructDataType\n\n\n",
    ]
    if structs:
        lines.insert(
            4,
            "from .types import "
            + ", ".join(sorted(_type_name(api_type.name) for api_type in structs))
            + "\n\n",
        )
    for api_type in structs:
        class_name = "DataType__" + _type_name(api_type.name)
        lines.append(f"class {class_name}(StructDataType):\n")
        lines.append(f"    {_literal(api_type.desc or 'Data wrapper for ' + api_type.name)}\n")
        lines.append(f"    PYTHON_TYPE = {_type_name(api_type.name)}\n")
        lines.append("    FIELDS: Tuple[Tuple[str, str], ...] = (\n")
        for field in api_type.fields or ():
            lines.append(f"        ({_literal(field.name)}, {_literal(field.type)}),\n")
        lines.append("    )\n\n\n")
    lines.append("STRUCT_TYPES = {\n")
    for api_type in structs:
        lines.append(
            f"    {_literal(api_type.name)}: DataType__{_type_name(api_type.name)},\n"
        )
    lines.append("}\n\n")
    lines.append("__all__ = [\n")
    for api_type in structs:
        lines.append(f"    {_literal('DataType__' + _type_name(api_type.name))},\n")
    lines.append("]\n")
    return "".join(lines)


def _generate_errors(api_ref: ApiRefData) -> str:
    lines = [
        AUTOGEN,
        "from __future__ import annotations\n\n",
        "from dataclasses import dataclass\n",
        "from typing import Dict, List, Optional, Tuple\n\n\n",
        "@dataclass(frozen=True)\n",
        "class ErrorPayloadField:\n",
        "    name: str\n",
        "    type: str\n",
        "    desc: str\n\n\n",
        "@dataclass(frozen=True)\n",
        "class ErrorDefinition:\n",
        "    id: int\n",
        "    code: str\n",
        "    name: str\n",
        "    desc: str\n",
        "    fix: str\n",
        "    payload: Tuple[ErrorPayloadField, ...]\n\n\n",
        "ERRORS: Dict[int, ErrorDefinition] = {\n",
    ]
    for error in api_ref.errors:
        error_id = _parse_id(error.id, f"Error {error.name}", 0xFFFFFFFF)
        fields = ", ".join(
            "ErrorPayloadField({!r}, {!r}, {!r})".format(
                field.name, field.type, field.desc
            )
            for field in error.payload
        )
        if len(error.payload) == 1:
            fields += ","
        lines.extend(
            [
                f"    {error_id}: ErrorDefinition(\n",
                f"        id={error_id},\n",
                f"        code={_literal(error.id)},\n",
                f"        name={_literal(error.name)},\n",
                f"        desc={_literal(error.desc)},\n",
                f"        fix={_literal(error.fix)},\n",
                f"        payload=({fields}),\n",
                "    ),\n",
            ]
        )
    lines.extend(
        [
            "}\n\n",
            "_ERROR_GROUPS: Dict[str, List[ErrorDefinition]] = {}\n",
            "for definition in ERRORS.values():\n",
            "    _ERROR_GROUPS.setdefault(definition.name, []).append(definition)\n",
            "ERRORS_BY_NAME: Dict[str, Tuple[ErrorDefinition, ...]] = {\n",
            "    name: tuple(definitions) for name, definitions in _ERROR_GROUPS.items()\n",
            "}\n\n",
            "def get_error_definition(error_id: int) -> Optional[ErrorDefinition]:\n",
            "    return ERRORS.get(error_id)\n\n\n",
            "def get_error_definitions(name: str) -> Tuple[ErrorDefinition, ...]:\n",
            "    return ERRORS_BY_NAME.get(name, ())\n\n\n",
            '__all__ = ["ErrorPayloadField", "ErrorDefinition", "ERRORS", "ERRORS_BY_NAME", "get_error_definition", "get_error_definitions"]\n',
        ]
    )
    return "".join(lines)


def _generate_module(module: ApiRefModule, name_map: Dict[str, str]) -> str:
    class_name = MODULE_CLASS_OVERRIDES.get(
        module.name, "".join(part.capitalize() for part in module.name.split("_")) + "Module"
    )
    result_classes = {
        _snake_case(action.name): class_name[: -len("Module")]
        + _pascal_case(_snake_case(action.name))
        + "Result"
        for action in module.actions
        if len(action.results) > 1
    }
    referenced_types = {
        base_name
        for action in module.actions
        for field in action.args + action.results
        for base_name, _ in [_array_type(field.type) or (field.type, None)]
        if base_name in name_map
    }
    typing_names = set()
    if any(_array_type(field.type) is not None for action in module.actions for field in action.args + action.results):
        typing_names.add("List")
    lines = [
        AUTOGEN,
    ]
    if typing_names:
        lines.append("from typing import " + ", ".join(sorted(typing_names)) + "\n")
    if result_classes:
        lines.append("from dataclasses import dataclass\n")
    lines.extend(
        [
            "\n",
            "from ..core.codec import make_data_type\n",
            "from ..core.module import Module\n",
            "from ..core.protocol import Protocol\n",
        ]
    )
    if referenced_types:
        lines.append(
            "from ..types import "
            + ", ".join(sorted(name_map[name] for name in referenced_types))
            + "\n"
        )
    if result_classes:
        lines.append("from ..core.models import StructModel\n")
    if result_classes:
        lines.append("\n")
        for action in module.actions:
            result_class = result_classes.get(_snake_case(action.name))
            if result_class is None:
                continue
            lines.append("@dataclass(frozen=True, eq=False)\n")
            lines.append(f"class {result_class}(StructModel):\n")
            for result in action.results:
                lines.append(
                    f"    {result.name}: {_type_hint(result.type, name_map)}\n"
                )
            lines.append("\n\n")
    lines.extend(
        [
            "\n\n",
            f"class {class_name}(Module):\n",
        f"    MODULE_ID = {_parse_id(module.id, 'Module ' + module.name, 0xFF)}\n\n",
        "    def __init__(self, protocol: Protocol):\n",
        "        super().__init__(self.MODULE_ID, protocol)\n",
        ]
    )
    if not module.actions:
        lines.append("\n")

    for action in module.actions:
        method_name = _snake_case(action.name)
        arguments = ", ".join(
            f"{argument.name}: {_type_hint(argument.type, name_map)}"
            for argument in action.args
        )
        lines.append("\n")
        lines.append(f"    async def {method_name}(self")
        if arguments:
            lines.append(f", {arguments}")
        return_hint = (
            "None"
            if not action.results
            else _type_hint(action.results[0].type, name_map)
            if len(action.results) == 1
            else result_classes[method_name]
        )
        lines.append(f") -> {return_hint}:\n")
        doc_lines = [action.desc, f"Implementation status: {action.impl}."]
        for argument in action.args:
            doc_lines.append(f":param {argument.name}: {argument.desc}")
        for result in action.results:
            doc_lines.append(f":return: {result.name}: {result.desc}")
        lines.append(f"        {_literal(chr(10).join(doc_lines))}\n")
        lines.append(
            "        response = await self.send_action(\n"
            if action.results
            else "        await self.send_action(\n"
        )
        lines.append(f"            {_parse_id(action.id, module.name + '.' + action.name, 0xFF)},\n")
        lines.append("            in_args=[\n")
        for argument in action.args:
            lines.append(
                f"                make_data_type({_literal(argument.type)}, {argument.name}),\n"
            )
        lines.append("            ],\n")
        lines.append("            out_args=[\n")
        for result in action.results:
            lines.append(f"                make_data_type({_literal(result.type)}),\n")
        lines.append("            ],\n")
        lines.append("        )\n")
        if not action.results:
            lines.append("        return None\n")
        else:
            lines.append("        if response is None:\n")
            lines.append("            raise RuntimeError('Action returned no result data')\n")
            if len(action.results) == 1:
                lines.append("        return response[0]\n")
            else:
                result_class = result_classes[method_name]
                values = ", ".join(
                    f"{result.name}=response[{index}]"
                    for index, result in enumerate(action.results)
                )
                lines.append(f"        return {result_class}({values})\n")
    return "".join(lines)


def _generate_modules_package(api_ref: ApiRefData, modules_folder: Path) -> None:
    name_map = {api_type.name: _type_name(api_type.name) for api_type in api_ref.types}
    imports = []
    exports = []
    generated_names = []
    for module in api_ref.modules:
        class_name = MODULE_CLASS_OVERRIDES.get(
            module.name, "".join(part.capitalize() for part in module.name.split("_")) + "Module"
        )
        imports.append(f"from .{module.name} import {class_name}\n")
        exports.append(f"    {_literal(class_name)},\n")
        generated_names.append(f"{module.name}.py")
        _write(
            modules_folder / f"{module.name}.py",
            _generate_module(module, name_map),
        )

    _write(
        modules_folder / "__init__.py",
        AUTOGEN + "\n" + "".join(imports) + "\n__all__ = [\n" + "".join(exports) + "]\n",
    )
    _write(
        modules_folder / "index.py",
        AUTOGEN
        + "\n"
        + "".join(imports)
        + "\n__all__ = [\n"
        + "".join(exports)
        + "]\n",
    )
    manifest_path = modules_folder / "_generated_modules.txt"
    if manifest_path.exists():
        old_names = set(manifest_path.read_text(encoding="utf-8").splitlines())
        for stale_name in old_names - set(generated_names):
            if (
                Path(stale_name).name != stale_name
                or not stale_name.endswith(".py")
                or stale_name in ("__init__.py", "index.py")
            ):
                raise ValueError(f"Invalid entry in generated-module manifest: {stale_name!r}")
            stale_path = modules_folder / stale_name
            if stale_path.is_file() and stale_path.read_text(encoding="utf-8").startswith(AUTOGEN):
                stale_path.unlink()
    _write(manifest_path, "\n".join(generated_names) + "\n")


def _generate_api_version(api_ref: ApiRefData) -> str:
    return AUTOGEN + f"API_VERSION = {_literal(api_ref.version)}\n"


def _generate_tny360(api_ref: ApiRefData) -> str:
    module_imports = [
        f"from .modules import {MODULE_CLASS_OVERRIDES.get(module.name, ''.join(part.capitalize() for part in module.name.split('_')) + 'Module')}\n"
        for module in api_ref.modules
    ]
    fields = [
        "from __future__ import annotations\n\n",
        "import asyncio\n",
        "import logging\n",
        "from typing import Callable, Dict, List, Literal, Optional\n\n",
        "from .api_version import API_VERSION\n",
        "from .core.protocol import Protocol\n",
        *module_imports,
        "\n\n",
        "_LOGGER = logging.getLogger(__name__)\n",
        "RobotEvent = Literal['connected', 'disconnected']\n\n\n",
        "class TNY360:\n",
        "    def __init__(self, ip: str = '192.168.4.1', port: int = 5621):\n",
        "        self._protocol = Protocol(ip, port)\n",
        "        self._latency = 0.0\n",
        "        self._latency_task: Optional[asyncio.Task[None]] = None\n",
        "        self._events: Dict[RobotEvent, List[Callable[[], None]]] = {\n",
        "            'connected': [], 'disconnected': []\n",
        "        }\n",
    ]
    for module in api_ref.modules:
        class_name = MODULE_CLASS_OVERRIDES.get(
            module.name, "".join(part.capitalize() for part in module.name.split("_")) + "Module"
        )
        fields.append(f"        self.{module.name} = {class_name}(self._protocol)\n")
    fields.extend(
        [
            "\n",
            "    def _emit(self, event: RobotEvent) -> None:\n",
            "        for listener in tuple(self._events[event]):\n",
            "            listener()\n\n",
            "    async def _check_protocol_version(self) -> None:\n",
            "        version_info = await self.system.ping()\n",
            "        robot_version = version_info['protocol_version']\n",
            "        sdk_version = tuple(int(part) for part in API_VERSION.split('.'))\n",
            "        robot_version_tuple = tuple(\n",
            "            robot_version[key] for key in ('major', 'minor', 'patch')\n",
            "        )\n",
            "        sdk_v_nbr = sdk_version[0] * 10000 + sdk_version[1] * 100 + sdk_version[2]\n",
            "        robot_v_nbr = robot_version_tuple[0] * 10000 + robot_version_tuple[1] * 100 + robot_version_tuple[2]\n",
            "        robot_older = robot_v_nbr < sdk_v_nbr\n",
            "        sdk_older = sdk_v_nbr < robot_v_nbr\n",
            "        has_major_mismatch = sdk_version[0] != robot_version_tuple[0]\n",
            "        has_minor_mismatch = sdk_version[1] != robot_version_tuple[1]\n",
            "        has_patch_mismatch = sdk_version[2] != robot_version_tuple[2]\n",
            "        robot_version_str = '.'.join(str(part) for part in robot_version_tuple)\n",
            "        message = None\n",
            "        message_color = '\\x1b[33m'\n",
            "        if has_major_mismatch:\n",
            "            if robot_older:\n",
            "                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is older than SDK version ({API_VERSION}). Please update the robot\\'s firmware to match the SDK version.')\n",
            "            elif sdk_older:\n",
            "                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is newer than SDK version ({API_VERSION}). Please update the SDK to match the robot\\'s firmware version.')\n",
            "            message_color = '\\x1b[31m'\n",
            "        elif has_minor_mismatch:\n",
            "            if robot_older:\n",
            "                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is older than SDK version ({API_VERSION}). Some features may not be available. Please update the robot\\'s firmware to match the SDK version.')\n",
            "            elif sdk_older:\n",
            "                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is newer than SDK version ({API_VERSION}). Some features may not be available. Please update the SDK to match the robot\\'s firmware version.')\n",
            "        elif has_patch_mismatch:\n",
            "            if robot_older:\n",
            "                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is older than SDK version ({API_VERSION}). If you encounter issues, please update the robot\\'s firmware to match the SDK version.')\n",
            "            elif sdk_older:\n",
            "                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is newer than SDK version ({API_VERSION}). If you encounter issues, please update the SDK to match the robot\\'s firmware version.')\n",
            "        if message is not None:\n",
            "            _LOGGER.warning('%s%s%s', message_color, message, '\\x1b[0m')\n\n",
            "    async def _latency_loop(self) -> None:\n",
            "        while self.connected:\n",
            "            loop = asyncio.get_running_loop()\n",
            "            start = loop.time()\n",
            "            try:\n",
            "                await self.system.ping()\n",
            "            except Exception:\n",
            "                _LOGGER.warning('Keepalive ping failed', exc_info=True)\n",
            "            else:\n",
            "                latency = (loop.time() - start) * 1000\n",
            "                self._latency = latency if self._latency == 0 else self._latency * 0.8 + latency * 0.2\n",
            "            await asyncio.sleep(2.0)\n\n",
            "    async def connect(self) -> None:\n",
            "        await self._protocol.connect()\n",
            "        try:\n",
            "            await self._check_protocol_version()\n",
            "        except BaseException:\n",
            "            await self._protocol.disconnect()\n",
            "            raise\n",
            "        self._emit('connected')\n",
            "        self._latency_task = asyncio.create_task(self._latency_loop())\n\n",
            "    async def disconnect(self) -> None:\n",
            "        if self._latency_task is not None:\n",
            "            self._latency_task.cancel()\n",
            "            try:\n",
            "                await self._latency_task\n",
            "            except asyncio.CancelledError:\n",
            "                pass\n",
            "            self._latency_task = None\n",
            "        await self._protocol.disconnect()\n",
            "        self._emit('disconnected')\n\n",
            "    def on(self, event: RobotEvent, listener: Callable[[], None]) -> TNY360:\n",
            "        if event not in self._events:\n",
            "            raise ValueError(f'Unsupported robot event: {event}')\n",
            "        self._events[event].append(listener)\n",
            "        return self\n\n",
            "    @property\n",
            "    def connected(self) -> bool:\n",
            "        return self._protocol.connected\n\n",
            "    @property\n",
            "    def ip(self) -> str:\n",
            "        return self._protocol.ip\n\n",
            "    @property\n",
            "    def port(self) -> int:\n",
            "        return self._protocol.port\n\n",
            "    @property\n",
            "    def latency(self) -> float:\n",
            "        return self._latency\n",
        ]
    )
    return AUTOGEN + "".join(fields)


def _generate_public_init(api_ref: ApiRefData) -> str:
    names = [_type_name(api_type.name) for api_type in api_ref.types] + ["JointId"]
    return (
        AUTOGEN
        + "\nfrom .tny360 import TNY360\n"
        + "from .api_version import API_VERSION\n"
        + "from .types import *\n"
        + "from .core.data_types import ArrayOf, Bool, Byte, Char, CharArray, Float32, Float64, Int8, Int16, Int32, StringType, UInt8, UInt16, UInt32\n"
        + "from .core.protocol import RequestError, Status, Type\n"
        + "from .errors import ERRORS, ERRORS_BY_NAME, ErrorDefinition, ErrorPayloadField, get_error_definition, get_error_definitions\n\n"
        + "__all__ = [\n"
        + '    "TNY360", "API_VERSION",\n'
        + "".join(f"    {_literal(name)},\n" for name in names)
        + '    "ArrayOf", "Bool", "Byte", "Char", "CharArray", "Float32", "Float64",\n'
        + '    "Int8", "Int16", "Int32", "StringType", "UInt8", "UInt16", "UInt32",\n'
        + '    "RequestError", "Status", "Type", "ERRORS", "ERRORS_BY_NAME",\n'
        + '    "ErrorDefinition", "ErrorPayloadField", "get_error_definition", "get_error_definitions",\n'
        + "]\n"
    )


def _write(path: Path, contents: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as file:
        file.write(contents)


def generate(api_ref: ApiRefData, src_folder: Path) -> None:
    _validate_api(api_ref)
    src_folder.mkdir(parents=True, exist_ok=True)
    modules_folder = src_folder / "modules"
    modules_folder.mkdir(parents=True, exist_ok=True)
    _write(src_folder / "types.py", _generate_types(api_ref))
    _write(src_folder / "custom_data_types.py", _generate_custom_data_types(api_ref))
    _write(src_folder / "errors.py", _generate_errors(api_ref))
    _write(src_folder / "api_version.py", _generate_api_version(api_ref))
    _generate_modules_package(api_ref, modules_folder)
    _write(src_folder / "tny360.py", _generate_tny360(api_ref))
    _write(src_folder / "__init__.py", _generate_public_init(api_ref))


def main(argv: Optional[Sequence[str]] = None) -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Generate the TNY-360 Python SDK from an api_ref.json file."
    )
    parser.add_argument("api_ref_json", type=Path, help="Path to the firmware api_ref.json")
    parser.add_argument(
        "src_folder",
        nargs="?",
        type=Path,
        default=repo_root / "src" / "tny_robotics",
        help="SDK package folder (default: src/tny_robotics)",
    )
    args = parser.parse_args(argv)
    api_ref = load_api_ref_file(args.api_ref_json)
    generate(api_ref, args.src_folder.resolve())
    print(f"Generated SDK v{api_ref.version} in {args.src_folder.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
