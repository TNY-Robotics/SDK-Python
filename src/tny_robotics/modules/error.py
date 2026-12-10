# Auto-generated from api_ref.json. Do not edit.

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import ErrorEvent


class ErrorModule(Module):
    MODULE_ID = 1

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def get_error_count(self) -> int:
        'Gets the number of errors.\nImplementation status: done.\n:return: count: The number of errors.'
        response = await self.send_action(
            0,
            in_args=[
            ],
            out_args=[
                make_data_type('uint16'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_error_event_by_index(self, index: int) -> ErrorEvent:
        'Gets the error event at the specified index.\nImplementation status: done.\n:param index: The index of the error event to retrieve (0 is the most recent event).\n:return: event: The error event at the specified index.'
        response = await self.send_action(
            1,
            in_args=[
                make_data_type('uint16', index),
            ],
            out_args=[
                make_data_type('ErrorEvent'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_error_event_by_id(self, event_id: int) -> ErrorEvent:
        'Gets the error event with the specified event ID.\nImplementation status: done.\n:param event_id: The event ID of the error event to retrieve.\n:return: event: The error event with the specified event ID.'
        response = await self.send_action(
            2,
            in_args=[
                make_data_type('uint16', event_id),
            ],
            out_args=[
                make_data_type('ErrorEvent'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def clear_error_events(self) -> None:
        'Clears all error events.\nImplementation status: done.'
        await self.send_action(
            3,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None
