# Auto-generated from api_ref.json. Do not edit.

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import Vec3f


class LegModule(Module):
    MODULE_ID = 4

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_enabled(self, leg_id: int, enabled_flag: int) -> None:
        'Sets the enabled state of the joints in a leg.\nImplementation status: done.\n:param leg_id: ID of the leg to set the enabled state for.\n:param enabled_flag: Bitfield representing the enabled state of each joint (bit 0 = hip, bit 1 = knee, bit 2 = ankle).'
        await self.send_action(
            0,
            in_args=[
                make_data_type('uint8', leg_id),
                make_data_type('uint8', enabled_flag),
            ],
            out_args=[
            ],
        )
        return None

    async def get_enabled(self, leg_id: int) -> int:
        'Gets the enabled state of the joints in a leg.\nImplementation status: done.\n:param leg_id: ID of the leg to get the enabled state for.\n:return: enabled_flag: Bitfield representing the enabled state of each joint (bit 0 = hip, bit 1 = knee, bit 2 = ankle).'
        response = await self.send_action(
            1,
            in_args=[
                make_data_type('uint8', leg_id),
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_target_position(self, leg_id: int, x_m: float, y_m: float, z_m: float) -> None:
        'Sets the target position of a leg.\nImplementation status: nope.\n:param leg_id: ID of the leg to set the position for.\n:param x_m: X coordinate of the target position in meters.\n:param y_m: Y coordinate of the target position in meters.\n:param z_m: Z coordinate of the target position in meters.'
        await self.send_action(
            2,
            in_args=[
                make_data_type('uint8', leg_id),
                make_data_type('float32', x_m),
                make_data_type('float32', y_m),
                make_data_type('float32', z_m),
            ],
            out_args=[
            ],
        )
        return None

    async def get_target_position(self, leg_id: int) -> Vec3f:
        'Gets the target position of a leg.\nImplementation status: todo.\n:param leg_id: ID of the leg to get the target position for.\n:return: pos: Target position of the leg in meters.'
        response = await self.send_action(
            3,
            in_args=[
                make_data_type('uint8', leg_id),
            ],
            out_args=[
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_current_position(self, leg_id: int) -> Vec3f:
        'Gets the current position of a leg.\nImplementation status: todo.\n:param leg_id: ID of the leg to get the current position for.\n:return: pos: Current position of the leg in meters.'
        response = await self.send_action(
            4,
            in_args=[
                make_data_type('uint8', leg_id),
            ],
            out_args=[
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_grounded(self, leg_id: int) -> bool:
        'Gets whether a leg is currently grounded.\nImplementation status: done.\n:param leg_id: ID of the leg to get the grounded state for.\n:return: grounded: Whether the leg is currently grounded.'
        response = await self.send_action(
            5,
            in_args=[
                make_data_type('uint8', leg_id),
            ],
            out_args=[
                make_data_type('bool'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_ground_sensor_voltage(self, leg_id: int) -> float:
        'Gets the voltage of the ground sensor for a leg.\nImplementation status: todo.\n:param leg_id: ID of the leg to get the ground sensor voltage for.\n:return: voltage: The voltage of the ground sensor in volts.'
        response = await self.send_action(
            6,
            in_args=[
                make_data_type('uint8', leg_id),
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]
