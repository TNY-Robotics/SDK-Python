# Auto-generated from api_ref.json. Do not edit.
from typing import List

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import JointCalibration_CalibrationData, JointCalibration_CalibrationState, JointConfig


class JointModule(Module):
    MODULE_ID = 5

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_enabled(self, joint_id: int, enabled: bool) -> None:
        'Sets the enabled state of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to set the enabled state for.\n:param enabled: Whether to enable (true) or disable (false) the joint.'
        await self.send_action(
            0,
            in_args=[
                make_data_type('uint8', joint_id),
                make_data_type('bool', enabled),
            ],
            out_args=[
            ],
        )
        return None

    async def get_enabled(self, joint_id: int) -> bool:
        'Gets the enabled state of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to get the enabled state for.\n:return: enabled: Whether the joint is currently enabled.'
        response = await self.send_action(
            1,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
                make_data_type('bool'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_target_angle(self, joint_id: int, angle: float) -> None:
        'Sets the target angle of a joint.\nImplementation status: nope.\n:param joint_id: ID of the joint to set the target angle for.\n:param angle: Target angle in radians.'
        await self.send_action(
            2,
            in_args=[
                make_data_type('uint8', joint_id),
                make_data_type('float32', angle),
            ],
            out_args=[
            ],
        )
        return None

    async def get_target_angle(self, joint_id: int) -> float:
        'Gets the target angle of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to get the target angle for.\n:return: angle: Target angle in radians.'
        response = await self.send_action(
            3,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_current_angle(self, joint_id: int) -> float:
        'Gets the current angle of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to get the current angle for.\n:return: angle: current angle in radians.'
        response = await self.send_action(
            4,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_config(self, joint_id: int) -> JointConfig:
        'Gets the configuration of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to get the configuration for.\n:return: config: Configuration of the joint.'
        response = await self.send_action(
            5,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
                make_data_type('JointConfig'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_target_angles(self, angles: List[float]) -> None:
        'Sets the target angles of all joints at once.\nImplementation status: nope.\n:param angles: Target angles for all joints in radians (order: see Joint::Id enum).'
        await self.send_action(
            6,
            in_args=[
                make_data_type('float32[14]', angles),
            ],
            out_args=[
            ],
        )
        return None

    async def get_target_angles(self) -> List[float]:
        'Gets the target angles of all joints at once.\nImplementation status: done.\n:return: angles: Target angles for all joints in radians (order: see Joint::Id enum).'
        response = await self.send_action(
            7,
            in_args=[
            ],
            out_args=[
                make_data_type('float32[14]'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_current_angles(self) -> List[float]:
        'Gets the feedback angles of all joints at once.\nImplementation status: done.\n:return: angles: Feedback angles for all joints in radians (order: see Joint::Id enum).'
        response = await self.send_action(
            8,
            in_args=[
            ],
            out_args=[
                make_data_type('float32[14]'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_calibration_state(self, joint_id: int) -> JointCalibration_CalibrationState:
        'Get the current calibration state of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to get the calibration state for.\n:return: state: Current calibration state of the joint.'
        response = await self.send_action(
            9,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
                make_data_type('JointCalibration::CalibrationState'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_calibration_data(self, joint_id: int) -> JointCalibration_CalibrationData:
        'Get the calibration data of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to get the calibration data for.\n:return: data: Calibration data of the joint.'
        response = await self.send_action(
            10,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
                make_data_type('JointCalibration::CalibrationData'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def set_calibration_data(self, joint_id: int, data: JointCalibration_CalibrationData) -> None:
        'Set the calibration data of a joint (NOTE : For manual calibration only).\nImplementation status: done.\n:param joint_id: ID of the joint to set the calibration data for.\n:param data: The new calibration data for the joint.'
        await self.send_action(
            11,
            in_args=[
                make_data_type('uint8', joint_id),
                make_data_type('JointCalibration::CalibrationData', data),
            ],
            out_args=[
            ],
        )
        return None

    async def delete_calibration_data(self, joint_id: int) -> None:
        'Delete the calibration data of a joint.\nImplementation status: done.\n:param joint_id: ID of the joint to delete the calibration data for.'
        await self.send_action(
            12,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
            ],
        )
        return None

    async def start_calibration(self, joint_id: int) -> None:
        'Start the calibration process for a joint (NOTE : Use getCalibrationState to follow the progress).\nImplementation status: done.\n:param joint_id: ID of the joint to start the calibration process for.'
        await self.send_action(
            13,
            in_args=[
                make_data_type('uint8', joint_id),
            ],
            out_args=[
            ],
        )
        return None

    async def stop_calibration(self) -> None:
        'Stop any ongoing calibration process for a joint\nImplementation status: done.'
        await self.send_action(
            14,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None
