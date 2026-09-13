from enum import IntEnum
from typing import TypedDict

from ..core.data_types import UInt8, UInt16, UInt32
from ..core.protocol import Flag, Protocol
from ..core.module import Module


class ErrorSeverity(IntEnum):
    Trace = 0
    Warning = 1
    Error = 2
    Critical = 3


class ErrorEvent(TypedDict):
    timestamp_ms: int
    event_id: int
    module: int
    subsystem: int
    code: int
    severity: ErrorSeverity
    payload_size: int
    payload: list[int]


class ErrorModule(Module):
    MODULE_ID = 0x13

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def get_error_count(self) -> int:
        res = await self.send_action(0x00, [], [UInt16()])
        if res is None: raise Exception("Failed to get error count")
        return int(res[0])

    async def get_error_event_by_index(self, index: int) -> ErrorEvent:
        return await self._get_error_event(0x01, index)

    async def get_error_event_by_id(self, event_id: int) -> ErrorEvent:
        return await self._get_error_event(0x02, event_id)

    async def clear_error_events(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x03, [], [], flags)

    async def _get_error_event(self, action_id: int, value: int) -> ErrorEvent:
        out_args = [
            UInt32(), UInt16(), UInt8(), UInt8(), UInt8(), UInt8(), UInt8(),
            *[UInt8() for _ in range(32)],
        ]
        res = await self.send_action(action_id, [UInt16(value)], out_args)
        if res is None: raise Exception("Failed to get error event")

        payload_size = int(res[6])
        return {
            'timestamp_ms': int(res[0]),
            'event_id': int(res[1]),
            'module': int(res[2]),
            'subsystem': int(res[3]),
            'code': int(res[4]),
            'severity': ErrorSeverity(res[5]),
            'payload_size': payload_size,
            'payload': [int(value) for value in res[7:39]],
        }