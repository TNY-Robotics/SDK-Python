from enum import IntEnum
from ..core.data_types import Float32, UInt8
from ..core.protocol import Flag, Protocol
from ..core.module import Module

class GaitType(IntEnum):
    Creep = 0
    Walk = 1
    Run = 2
    Jump = 3

class GaitModule(Module):
    MODULE_ID = 0x02

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_type(self, gait_type: GaitType, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x00, [UInt8(gait_type)], [], flags)

    async def get_type(self) -> GaitType:
        res = await self.send_action(0x01, [], [UInt8()])
        if res is None: raise Exception("Failed to get gait type")
        return GaitType(res[0])

    async def set_frequency(self, frequency: float, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x02, [Float32(frequency)], [], flags)

    async def get_frequency(self) -> float:
        res = await self.send_action(0x03, [], [Float32()])
        if res is None: raise Exception("Failed to get gait frequency")
        return float(res[0])

    async def set_duty_factor(self, value: float, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x04, [Float32(value)], [], flags)

    async def get_duty_factor(self) -> float:
        res = await self.send_action(0x05, [], [Float32()])
        if res is None: raise Exception("Failed to get gait duty factor")
        return float(res[0])

    async def set_step_height(self, value: float, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x06, [Float32(value)], [], flags)

    async def get_step_height(self) -> float:
        res = await self.send_action(0x07, [], [Float32()])
        if res is None: raise Exception("Failed to get gait step height")
        return float(res[0])

    async def set_stance_depth(self, value: float, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x08, [Float32(value)], [], flags)

    async def get_stance_depth(self) -> float:
        res = await self.send_action(0x09, [], [Float32()])
        if res is None: raise Exception("Failed to get gait stance depth")
        return float(res[0])

    async def set_leg_spread(self, spread_x: float, spread_y: float, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x0A, [Float32(spread_x), Float32(spread_y)], [], flags)

    async def get_leg_spread(self) -> list[float]:
        res = await self.send_action(0x0B, [], [Float32(), Float32()])
        if res is None: raise Exception("Failed to get gait leg spread")
        return [float(value) for value in res]

