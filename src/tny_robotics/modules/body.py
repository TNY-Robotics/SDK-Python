# Auto-generated from api_ref.json. Do not edit.
from dataclasses import dataclass

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import GaitPlanner_GaitConfig, Vec3f
from ..core.models import StructModel

@dataclass(frozen=True, eq=False)
class BodyGetCurrentVelocityResult(StructModel):
    x_ms: float
    y_ms: float
    z_rads: float


@dataclass(frozen=True, eq=False)
class BodyGetTargetPostureResult(StructModel):
    pos: Vec3f
    rot: Vec3f


@dataclass(frozen=True, eq=False)
class BodyGetCurrentPostureResult(StructModel):
    pos: Vec3f
    rot: Vec3f




class BodyModule(Module):
    MODULE_ID = 3

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_enabled(self, enabled_flag: int) -> None:
        'Sets the enabled state of the body joints.\nImplementation status: done.\n:param enabled_flag: Bitfield representing the enabled state of each joint (see JointId).'
        await self.send_action(
            0,
            in_args=[
                make_data_type('uint16', enabled_flag),
            ],
            out_args=[
            ],
        )
        return None

    async def get_enabled(self) -> int:
        'Gets the enabled state of the body joints.\nImplementation status: done.\n:return: enabled_flag: Bitfield representing the enabled state of each joint (see JointId).'
        response = await self.send_action(
            1,
            in_args=[
            ],
            out_args=[
                make_data_type('uint16'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def enable_smooth(self) -> float:
        'Enables the whole body smoothly, going slowly into stand position.\nImplementation status: done.\n:return: time: Estimated time in seconds for the smooth enable to complete.'
        response = await self.send_action(
            2,
            in_args=[
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def disable_smooth(self) -> float:
        'Disables the whole body smoothly, going slowly to a rest position before disabling all joints.\nImplementation status: done.\n:return: time: Estimated time in seconds for the smooth disable to complete.'
        response = await self.send_action(
            3,
            in_args=[
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_target_velocity(self, vel: Vec3f) -> None:
        "Sets the target velocity of the robot's body.\nImplementation status: done.\n:param vel: Target velocity of the body (x[m/s], y[m/s], z[rad/s])."
        await self.send_action(
            4,
            in_args=[
                make_data_type('Vec3f', vel),
            ],
            out_args=[
            ],
        )
        return None

    async def get_target_velocity(self) -> Vec3f:
        "Gets the target velocity of the robot's body.\nImplementation status: done.\n:return: vel: Target velocity of the body (x[m/s], y[m/s], z[rad/s])."
        response = await self.send_action(
            5,
            in_args=[
            ],
            out_args=[
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_current_velocity(self) -> BodyGetCurrentVelocityResult:
        "Gets the current velocity of the robot's body (odometry).\nImplementation status: nope.\n:return: x_ms: X velocity in meters per second.\n:return: y_ms: Y velocity in meters per second.\n:return: z_rads: Rotational velocity around Z axis in radians per second."
        response = await self.send_action(
            6,
            in_args=[
            ],
            out_args=[
                make_data_type('float32'),
                make_data_type('float32'),
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return BodyGetCurrentVelocityResult(x_ms=response[0], y_ms=response[1], z_rads=response[2])

    async def set_target_posture(self, pos: Vec3f, rot: Vec3f) -> None:
        "Sets the target posture of the robot's body.\nImplementation status: done.\n:param pos: position in meters (in ground frame).\n:param rot: rotation in radians (Euler XYZ)."
        await self.send_action(
            7,
            in_args=[
                make_data_type('Vec3f', pos),
                make_data_type('Vec3f', rot),
            ],
            out_args=[
            ],
        )
        return None

    async def get_target_posture(self) -> BodyGetTargetPostureResult:
        "Gets the target posture of the robot's body.\nImplementation status: done.\n:return: pos: position of the body in meters (in ground frame).\n:return: rot: rotation of the body in radians (Euler XYZ)."
        response = await self.send_action(
            8,
            in_args=[
            ],
            out_args=[
                make_data_type('Vec3f'),
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return BodyGetTargetPostureResult(pos=response[0], rot=response[1])

    async def get_current_posture(self) -> BodyGetCurrentPostureResult:
        "Gets the current posture of the robot's body.\nImplementation status: nope.\n:return: pos: position of the body in meters.\n:return: rot: rotation of the body in radians (Euler XYZ)."
        response = await self.send_action(
            9,
            in_args=[
            ],
            out_args=[
                make_data_type('Vec3f'),
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return BodyGetCurrentPostureResult(pos=response[0], rot=response[1])

    async def set_gait_config(self, gait_config: GaitPlanner_GaitConfig) -> None:
        'Sets the gait configuration for body movements.\nImplementation status: done.\n:param gait_config: The gait configuration to set.'
        await self.send_action(
            10,
            in_args=[
                make_data_type('GaitPlanner::GaitConfig', gait_config),
            ],
            out_args=[
            ],
        )
        return None

    async def get_gait_config(self) -> GaitPlanner_GaitConfig:
        'Gets the gait configuration for body movements.\nImplementation status: done.\n:return: gait_config: The gait configuration to get.'
        response = await self.send_action(
            11,
            in_args=[
            ],
            out_args=[
                make_data_type('GaitPlanner::GaitConfig'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]
