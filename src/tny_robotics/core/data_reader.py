from __future__ import annotations

from .data_types import DataType


class DataReader:
    def __init__(self, data: bytes):
        self.buffer = data
        self.offset = 0

    def read(self, data_type: DataType) -> DataType:
        value = data_type.from_bytes(self.buffer, self.offset)
        consumed = value.size()
        if self.offset + consumed > len(self.buffer):
            raise ValueError("Not enough data to read")
        self.offset += consumed
        return value
