# Auto-generated from api_ref.json. Do not edit.

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol


class PowerModule(Module):
    MODULE_ID = 8

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def get_voltage(self) -> float:
        'Gets the current voltage of the robot.\nImplementation status: done.\n:return: voltage_v: Current voltage in volts.'
        response = await self.send_action(
            0,
            in_args=[
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_current(self) -> float:
        'Gets the current current of the robot.\nImplementation status: done.\n:return: current_a: Current current in amps.'
        response = await self.send_action(
            1,
            in_args=[
            ],
            out_args=[
                make_data_type('float32'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_power(self) -> float:
        'Gets the current power consumption of the robot.\nImplementation status: done.\n:return: power_w: Current power consumption in watts.'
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
