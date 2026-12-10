# Auto-generated from api_ref.json. Do not edit.

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import Face_EyesInfo


class FaceModule(Module):
    MODULE_ID = 11

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_eyes_infos(self, eyes_info: Face_EyesInfo) -> None:
        "Sets the current eyes infos for the robot's face.\nImplementation status: done.\n:param eyes_info: The eyes infos to set."
        await self.send_action(
            0,
            in_args=[
                make_data_type('Face::EyesInfo', eyes_info),
            ],
            out_args=[
            ],
        )
        return None
