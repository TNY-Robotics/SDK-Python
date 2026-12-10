# Auto-generated from api_ref.json. Do not edit.

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol


class MotorModule(Module):
    MODULE_ID = 6

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_duty_cycle(self, joint_id: int, duty_cycle: float) -> None:
        'Sets the duty cycle of a motor.\nImplementation status: nope.\n:param joint_id: ID of the joint to set the duty cycle for.\n:param duty_cycle: Duty cycle to set in ms (between 0.0 and 5.0).'
        await self.send_action(
            0,
            in_args=[
                make_data_type('uint8', joint_id),
                make_data_type('float32', duty_cycle),
            ],
            out_args=[
            ],
        )
        return None

    async def get_duty_cycle(self, joint_id: int) -> float:
        'Gets the current duty cycle of a motor.\nImplementation status: nope.\n:param joint_id: ID of the joint to get the duty cycle for.\n:return: duty_cycle: Current duty cycle in ms (between 0.0 and 5.0).'
        response = await self.send_action(
            1,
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

    async def get_feedback_voltage(self, joint_id: int) -> float:
        'Gets the feedback voltage of a motor.\nImplementation status: nope.\n:param joint_id: ID of the joint to get the feedback voltage for.\n:return: voltage: Feedback voltage in volts.'
        response = await self.send_action(
            2,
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
