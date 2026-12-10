# Auto-generated from api_ref.json. Do not edit.
from typing import List

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol


class I2CModule(Module):
    MODULE_ID = 14

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def ping_device(self, address: int) -> bool:
        'Pings an I2C device at the specified address to check if it is present on the bus.\nImplementation status: done.\n:param address: I2C address of the device to ping.\n:return: found: Whether a device responded at the specified address.'
        response = await self.send_action(
            0,
            in_args=[
                make_data_type('uint8', address),
            ],
            out_args=[
                make_data_type('bool'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def write_registers(self, address: int, reg_address: int, length: int, data: List[int]) -> None:
        'Writes a sequence of bytes to a register of an I2C device.\nImplementation status: done.\n:param address: I2C address of the device to write to.\n:param reg_address: Register address to write to.\n:param length: Number of bytes to write.\n:param data: Data bytes to write to the register.'
        await self.send_action(
            1,
            in_args=[
                make_data_type('uint8', address),
                make_data_type('uint8', reg_address),
                make_data_type('uint8', length),
                make_data_type('byte[]', data),
            ],
            out_args=[
            ],
        )
        return None

    async def read_registers(self, address: int, reg_address: int, length: int) -> List[int]:
        'Reads a sequence of bytes from a register of an I2C device.\nImplementation status: done.\n:param address: I2C address of the device to read from.\n:param reg_address: Register address to read from.\n:param length: Number of bytes to read.\n:return: data: Read data bytes (of specified length).'
        response = await self.send_action(
            2,
            in_args=[
                make_data_type('uint8', address),
                make_data_type('uint8', reg_address),
                make_data_type('uint8', length),
            ],
            out_args=[
                make_data_type('byte[]'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]
