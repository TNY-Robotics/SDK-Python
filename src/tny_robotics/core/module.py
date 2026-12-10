from __future__ import annotations

from typing import Any, List, Optional, Sequence

from .data_reader import DataReader
from .data_types import DataType, StringType
from .data_writer import DataWriter
from .protocol import Protocol


class Module:
    def __init__(self, module_id: int, protocol: Protocol):
        if not 0 <= module_id <= 0xFF:
            raise ValueError("Module ID must be between 0 and 255")
        self.module_id = module_id
        self.protocol = protocol

    async def send_action(
        self,
        action_id: int,
        in_args: Optional[Sequence[DataType]] = None,
        out_args: Optional[Sequence[DataType]] = None,
    ) -> Optional[List[Any]]:
        if not 0 <= action_id <= 0xFF:
            raise ValueError(f"Action ID {action_id} must be between 0 and 255")

        writer = DataWriter()
        for arg in in_args or ():
            writer.write(arg)
        response = await self.protocol.send_request(
            self.module_id, action_id, writer.to_bytes()
        )

        if not out_args:
            if response:
                raise ValueError("Unexpected response payload for action without results")
            return None

        reader = DataReader(response)
        results = [reader.read(data_type).value for data_type in out_args]
        if reader.offset != len(reader.buffer):
            trailing_data = reader.buffer[reader.offset :]
            has_string_terminator = (
                isinstance(out_args[-1], StringType) and trailing_data == b"\0"
            )
            if not has_string_terminator:
                raise ValueError("Response contains unexpected trailing data")
        return results
