from ..core.data_types import Bool, UInt8
from ..core.protocol import Flag, Protocol
from ..core.module import Module


class DiagnosticModule(Module):
    MODULE_ID = 0x14

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def is_enabled(self) -> bool:
        res = await self.send_action(0x00, [], [Bool()])
        if res is None: raise Exception("Failed to get diagnostic mode state")
        return bool(res[0])

    async def reboot_in_diagnostic_mode(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x01, [], [], flags)

    async def reboot_in_normal_mode(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x02, [], [], flags)

    async def check_led(self) -> int:
        return await self._check(0x03, "LED")

    async def check_i2c(self) -> int:
        return await self._check(0x04, "I2C")

    async def check_speaker(self) -> int:
        return await self._check(0x05, "speaker")

    async def check_microphone(self) -> int:
        return await self._check(0x06, "microphone")

    async def check_camera(self) -> int:
        return await self._check(0x07, "camera")

    async def check_laser(self) -> int:
        return await self._check(0x08, "laser")

    async def check_imu(self) -> int:
        return await self._check(0x09, "IMU")

    async def check_power(self) -> int:
        return await self._check(0x0A, "power")

    async def check_motor_driver(self) -> int:
        return await self._check(0x0B, "motor driver")

    async def check_analog_reader(self) -> int:
        return await self._check(0x0C, "analog reader")

    async def check_control_loop(self) -> int:
        return await self._check(0x0D, "control loop")

    async def check_decision_loop(self) -> int:
        return await self._check(0x0E, "decision loop")

    async def _check(self, action_id: int, component: str) -> int:
        res = await self.send_action(action_id, [], [UInt8()])
        if res is None: raise Exception(f"Failed to check {component}")
        return int(res[0])