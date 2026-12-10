# Auto-generated from api_ref.json. Do not edit.
from dataclasses import dataclass

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import CPUUsage, ControlMode, Log_LineInfo, RAMUsage, Version
from ..core.models import StructModel

@dataclass(frozen=True, eq=False)
class SystemPingResult(StructModel):
    protocol_version: Version
    firmware_version: Version


@dataclass(frozen=True, eq=False)
class SystemGetStatisticsResult(StructModel):
    temp_c: float
    cpu_usage: CPUUsage
    ram_usage: RAMUsage




class SystemModule(Module):
    MODULE_ID = 0

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def ping(self) -> SystemPingResult:
        'Pings the robot to check connection status.\nImplementation status: done.\n:return: protocol_version: Protocol version (major, minor, patch).\n:return: firmware_version: Firmware version (major, minor, patch).'
        response = await self.send_action(
            0,
            in_args=[
            ],
            out_args=[
                make_data_type('Version'),
                make_data_type('Version'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return SystemPingResult(protocol_version=response[0], firmware_version=response[1])

    async def get_statistics(self) -> SystemGetStatisticsResult:
        'Gets system statistics including temperature, CPU usage, and RAM usage.\nImplementation status: done.\n:return: temp_c: Current temperature in Celsius.\n:return: cpu_usage: Current CPU usage statistics.\n:return: ram_usage: Current RAM usage statistics.'
        response = await self.send_action(
            1,
            in_args=[
            ],
            out_args=[
                make_data_type('float32'),
                make_data_type('CPUUsage'),
                make_data_type('RAMUsage'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return SystemGetStatisticsResult(temp_c=response[0], cpu_usage=response[1], ram_usage=response[2])

    async def reboot(self) -> None:
        'Reboots the robot.\nImplementation status: done.'
        await self.send_action(
            2,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def get_nb_log_lines(self) -> int:
        'Gets the number of log lines.\nImplementation status: done.\n:return: count: Number of log lines.'
        response = await self.send_action(
            3,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_log_line(self, index: int) -> Log_LineInfo:
        'Gets a specific log line by index.\nImplementation status: done.\n:param index: Index of the log line to retrieve (0-based).\n:return: line: Log line structure (see Log::LineInfo).'
        response = await self.send_action(
            4,
            in_args=[
                make_data_type('uint8', index),
            ],
            out_args=[
                make_data_type('Log::LineInfo'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_control_mode(self, mode: ControlMode) -> None:
        'Set the control mode of the robot (e.g., body, leg, joint, motor).\nImplementation status: done.\n:param mode: Control mode to set for the robot.'
        await self.send_action(
            5,
            in_args=[
                make_data_type('ControlMode', mode),
            ],
            out_args=[
            ],
        )
        return None

    async def get_control_mode(self) -> ControlMode:
        'Gets the current control mode of the robot.\nImplementation status: done.\n:return: mode: The current control mode of the robot.'
        response = await self.send_action(
            6,
            in_args=[
            ],
            out_args=[
                make_data_type('ControlMode'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]
