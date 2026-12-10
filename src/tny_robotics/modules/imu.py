# Auto-generated from api_ref.json. Do not edit.
from typing import List

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import Quatf, Vec3f


class IMUModule(Module):
    MODULE_ID = 7

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def get_acceleration(self) -> Vec3f:
        'Gets the current acceleration vector from the IMU.\nImplementation status: done.\n:return: acceleration: Acceleration vector in m/s^2 (x, y, z).'
        response = await self.send_action(
            0,
            in_args=[
            ],
            out_args=[
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_angular_velocity(self) -> Vec3f:
        'Gets the current angular velocity vector from the IMU.\nImplementation status: done.\n:return: angular_velocity: Angular velocity vector in rad/s (x, y, z).'
        response = await self.send_action(
            1,
            in_args=[
            ],
            out_args=[
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_down_vector(self) -> Vec3f:
        'Gets the current down vector of the robot.\nImplementation status: done.\n:return: down_vector: Down vector in body frame.'
        response = await self.send_action(
            2,
            in_args=[
            ],
            out_args=[
                make_data_type('Vec3f'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_orientation(self) -> Quatf:
        "Gets the current orientation of the robot as a rotation quaternion.\nImplementation status: done.\n:return: orientation: Rotation quaternion representing the robot's orientation (world frame)."
        response = await self.send_action(
            3,
            in_args=[
            ],
            out_args=[
                make_data_type('Quatf'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_calibration_state(self) -> int:
        'Gets the current calibration state of the IMU.\nImplementation status: nope.\n:return: state: Calibration state (0 = not calibrated, 1 = calibrating, 2 = calibrated).'
        response = await self.send_action(
            4,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_calibration_data(self) -> List[int]:
        'Gets the current calibration data of the IMU.\nImplementation status: nope.\n:return: data: Calibration data blob (format TBD).'
        response = await self.send_action(
            5,
            in_args=[
            ],
            out_args=[
                make_data_type('byte[]'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_calibration_data(self, data: List[int]) -> None:
        'Sets the calibration data of the IMU.\nImplementation status: nope.\n:param data: Calibration data blob (format TBD).'
        await self.send_action(
            6,
            in_args=[
                make_data_type('byte[]', data),
            ],
            out_args=[
            ],
        )
        return None

    async def delete_calibration_data(self) -> None:
        'Deletes the current calibration data of the IMU.\nImplementation status: nope.'
        await self.send_action(
            7,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def start_calibration(self) -> None:
        'Starts the calibration process for the IMU.\nImplementation status: nope.'
        await self.send_action(
            8,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def stop_calibration(self) -> None:
        'Stops the calibration process for the IMU.\nImplementation status: nope.'
        await self.send_action(
            9,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None
