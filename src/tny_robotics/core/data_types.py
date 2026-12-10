from __future__ import annotations

import struct
from abc import ABC, abstractmethod
from enum import IntEnum
from typing import Any, Mapping, Optional, Sequence, Tuple


def _unpack(fmt: str, data: bytes, offset: int) -> tuple:
    size = struct.calcsize(fmt)
    if offset < 0 or offset + size > len(data):
        raise ValueError("Not enough data to read")
    return struct.unpack_from(fmt, data, offset)


class DataType(ABC):
    value: Any

    @abstractmethod
    def size(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def to_bytes(self) -> bytes:
        raise NotImplementedError

    @abstractmethod
    def from_bytes(self, data: bytes, offset: int) -> DataType:
        raise NotImplementedError


class _IntegerType(DataType):
    FORMAT = ""
    MIN_VALUE = 0
    MAX_VALUE = 0

    def __init__(self, value: int = 0):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Integer data types require an integer value")
        if not self.MIN_VALUE <= value <= self.MAX_VALUE:
            raise ValueError(
                f"Value must be between {self.MIN_VALUE} and {self.MAX_VALUE}"
            )
        self.value = value

    def size(self) -> int:
        return struct.calcsize(self.FORMAT)

    def to_bytes(self) -> bytes:
        return struct.pack(self.FORMAT, self.value)

    def from_bytes(self, data: bytes, offset: int) -> DataType:
        return type(self)(_unpack(self.FORMAT, data, offset)[0])


class UInt8(_IntegerType):
    FORMAT = "<B"
    MIN_VALUE = 0
    MAX_VALUE = 0xFF


class Byte(UInt8):
    pass


class Int8(_IntegerType):
    FORMAT = "<b"
    MIN_VALUE = -0x80
    MAX_VALUE = 0x7F


class UInt16(_IntegerType):
    FORMAT = "<H"
    MIN_VALUE = 0
    MAX_VALUE = 0xFFFF


class Int16(_IntegerType):
    FORMAT = "<h"
    MIN_VALUE = -0x8000
    MAX_VALUE = 0x7FFF


class UInt32(_IntegerType):
    FORMAT = "<I"
    MIN_VALUE = 0
    MAX_VALUE = 0xFFFFFFFF


class Int32(_IntegerType):
    FORMAT = "<i"
    MIN_VALUE = -0x80000000
    MAX_VALUE = 0x7FFFFFFF


class Float32(DataType):
    FORMAT = "<f"

    def __init__(self, value: float = 0.0):
        self.value = float(value)

    def size(self) -> int:
        return 4

    def to_bytes(self) -> bytes:
        return struct.pack(self.FORMAT, self.value)

    def from_bytes(self, data: bytes, offset: int) -> Float32:
        return Float32(_unpack(self.FORMAT, data, offset)[0])


class Float64(DataType):
    FORMAT = "<d"

    def __init__(self, value: float = 0.0):
        self.value = float(value)

    def size(self) -> int:
        return 8

    def to_bytes(self) -> bytes:
        return struct.pack(self.FORMAT, self.value)

    def from_bytes(self, data: bytes, offset: int) -> Float64:
        return Float64(_unpack(self.FORMAT, data, offset)[0])


class Bool(DataType):
    def __init__(self, value: bool = False):
        if not isinstance(value, bool):
            raise TypeError("Boolean data types require a bool value")
        self.value = value

    def size(self) -> int:
        return 1

    def to_bytes(self) -> bytes:
        return struct.pack("<?", self.value)

    def from_bytes(self, data: bytes, offset: int) -> Bool:
        return Bool(_unpack("<?", data, offset)[0])


class Char(DataType):
    def __init__(self, value: str = "\0"):
        if len(value) != 1 or ord(value) > 0x7F:
            raise ValueError("Char must be a single ASCII character")
        self.value = value

    def size(self) -> int:
        return 1

    def to_bytes(self) -> bytes:
        return self.value.encode("ascii")

    def from_bytes(self, data: bytes, offset: int) -> Char:
        raw = data[offset : offset + 1]
        if offset < 0 or len(raw) != 1:
            raise ValueError("Not enough data to read character")
        return Char(raw.decode("ascii"))


class StringType(DataType):
    def __init__(self, value: str = ""):
        encoded = value.encode("ascii")
        if len(encoded) > 0xFFFF:
            raise ValueError("String length must be between 0 and 65535")
        self.value = value

    def size(self) -> int:
        return len(self.value.encode("ascii")) + 2

    def to_bytes(self) -> bytes:
        encoded = self.value.encode("ascii")
        return struct.pack("<H", len(encoded)) + encoded

    def from_bytes(self, data: bytes, offset: int) -> StringType:
        length = _unpack("<H", data, offset)[0]
        start = offset + 2
        end = start + length
        if end > len(data):
            raise ValueError("Not enough data to read string")
        return StringType(data[start:end].decode("ascii"))


class CharArray(DataType):
    def __init__(self, length: int, value: str = ""):
        if length < 0:
            raise ValueError("Character array length cannot be negative")
        encoded = value.encode("ascii")
        if len(encoded) > length:
            raise ValueError(f"String length must be between 0 and {length}")
        self.length = length
        self.value = value

    def size(self) -> int:
        return self.length

    def to_bytes(self) -> bytes:
        return self.value.encode("ascii").ljust(self.length, b"\0")

    def from_bytes(self, data: bytes, offset: int) -> CharArray:
        raw = data[offset : offset + self.length]
        if offset < 0 or len(raw) != self.length:
            raise ValueError("Not enough data to read character array")
        return CharArray(self.length, raw.split(b"\0", 1)[0].decode("ascii"))


class EnumDataType(DataType):
    def __init__(self, enum_type: type[IntEnum], value: Optional[IntEnum] = None):
        self.enum_type = enum_type
        self.value = enum_type(0 if value is None else value)

    def size(self) -> int:
        return 1

    def to_bytes(self) -> bytes:
        return UInt8(int(self.value)).to_bytes()

    def from_bytes(self, data: bytes, offset: int) -> EnumDataType:
        return EnumDataType(
            self.enum_type, self.enum_type(UInt8().from_bytes(data, offset).value)
        )


class ArrayOf(DataType):
    def __init__(
        self,
        element_type: DataType,
        items: Optional[Sequence[DataType]] = None,
        fixed_length: Optional[int] = None,
    ):
        self.element_type = element_type
        self.items = list(items or [])
        self.fixed_length = fixed_length
        if fixed_length is not None and len(self.items) != fixed_length:
            raise ValueError(
                f"Expected {fixed_length} array items, received {len(self.items)}"
            )
        self.value = [item.value for item in self.items]

    def size(self) -> int:
        return sum(item.size() for item in self.items)

    def to_bytes(self) -> bytes:
        return b"".join(item.to_bytes() for item in self.items)

    def from_bytes(self, data: bytes, offset: int) -> ArrayOf:
        items = []
        cursor = offset
        while cursor < len(data) and (
            self.fixed_length is None or len(items) < self.fixed_length
        ):
            item = self.element_type.from_bytes(data, cursor)
            item_size = item.size()
            if item_size <= 0 or cursor + item_size > len(data):
                raise ValueError("Invalid array element size")
            items.append(item)
            cursor += item_size
        if self.fixed_length is not None and len(items) != self.fixed_length:
            raise ValueError("Not enough data to read fixed-length array")
        return ArrayOf(self.element_type, items, self.fixed_length)


class StructDataType(DataType):
    FIELDS: Tuple[Tuple[str, str], ...] = ()
    PYTHON_TYPE: Optional[type] = None

    def __init__(self, value: Optional[Mapping[str, Any]] = None):
        if value is not None and not isinstance(value, Mapping):
            raise TypeError(f"{type(self).__name__} requires a mapping value")
        self._use_defaults = value is None
        self.value = {} if value is None else value

    def _field_value(self, name: str, type_name: str) -> Any:
        from .codec import default_value

        if name in self.value:
            return self.value[name]
        if self._use_defaults:
            return default_value(type_name)
        raise ValueError(f"Missing field {name!r} in {type(self).__name__}")

    def size(self) -> int:
        from .codec import make_data_type

        return sum(
            make_data_type(type_name, self._field_value(name, type_name)).size()
            for name, type_name in self.FIELDS
        )

    def to_bytes(self) -> bytes:
        from .codec import make_data_type

        return b"".join(
            make_data_type(type_name, self._field_value(name, type_name)).to_bytes()
            for name, type_name in self.FIELDS
        )

    def from_bytes(self, data: bytes, offset: int) -> StructDataType:
        from .codec import make_data_type

        values = {}
        cursor = offset
        for name, type_name in self.FIELDS:
            data_type = make_data_type(type_name)
            parsed = data_type.from_bytes(data, cursor)
            values[name] = parsed.value
            cursor += parsed.size()
        value = values
        if self.PYTHON_TYPE is not None:
            value = self.PYTHON_TYPE(**values)
        return type(self)(value)
