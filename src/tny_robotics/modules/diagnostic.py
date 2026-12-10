# Auto-generated from api_ref.json. Do not edit.

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol


class DiagnosticModule(Module):
    MODULE_ID = 2

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def is_enabled(self) -> bool:
        'Returns if the robot is currently in diagnostic mode.\nImplementation status: done.\n:return: enabled: Whether diagnostic mode is enabled.'
        response = await self.send_action(
            0,
            in_args=[
            ],
            out_args=[
                make_data_type('bool'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def reboot_in_diagnostic_mode(self) -> None:
        'Reboots the robot in diagnostic mode.\nImplementation status: done.'
        await self.send_action(
            1,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def reboot_in_normal_mode(self) -> None:
        'Reboots the robot in normal mode.\nImplementation status: done.'
        await self.send_action(
            2,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def check_led(self) -> int:
        'Checks the status of the LED module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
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

    async def check_i2_c(self) -> int:
        'Checks the status of the I2C module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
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

    async def check_speaker(self) -> int:
        'Checks the status of the Speaker module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            5,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_microphone(self) -> int:
        'Checks the status of the Microphone module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            6,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_camera(self) -> int:
        'Checks the status of the Camera module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            7,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_laser(self) -> int:
        'Checks the status of the Laser module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            8,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_imu(self) -> int:
        'Checks the status of the IMU module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            9,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_power(self) -> int:
        'Checks the status of the Power module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            10,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_motor_driver(self) -> int:
        'Checks the status of the Motor Driver module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            11,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_analog_reader(self) -> int:
        'Checks the status of the Analog Reader module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            12,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_control_loop(self) -> int:
        'Checks the status of the Control Loop module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            13,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def check_decision_loop(self) -> int:
        'Checks the status of the Decision Loop module.\nImplementation status: done.\n:return: result: 0 in case of success, error id otherwise.'
        response = await self.send_action(
            14,
            in_args=[
            ],
            out_args=[
                make_data_type('uint8'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]
