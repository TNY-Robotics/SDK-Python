# Auto-generated from api_ref.json. Do not edit.
from typing import List
from dataclasses import dataclass

from ..core.codec import make_data_type
from ..core.module import Module
from ..core.protocol import Protocol
from ..types import WiFi_APDescription, WiFi_Mode, WiFi_State
from ..core.models import StructModel

@dataclass(frozen=True, eq=False)
class WiFiScanApResult(StructModel):
    nb_aps: int
    aps: List[WiFi_APDescription]




class WiFiModule(Module):
    MODULE_ID = 16

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def connect_to_ap(self, ssid: str, password: str) -> None:
        'Connects to a Wi-Fi access point with the given SSID and password.\nImplementation status: done.\n:param ssid: The SSID of the access point to connect to.\n:param password: The password of the access point to connect to.'
        await self.send_action(
            0,
            in_args=[
                make_data_type('string', ssid),
                make_data_type('string', password),
            ],
            out_args=[
            ],
        )
        return None

    async def disconnect_from_ap(self) -> None:
        'Disconnects from the currently connected access point.\nImplementation status: done.'
        await self.send_action(
            1,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def has_stored_ap_credentials(self) -> bool:
        "Returns whether a known access point is stored in the robot's memory.\nImplementation status: done.\n:return: has_credentials: Whether a known access point is stored in the robot's memory"
        response = await self.send_action(
            2,
            in_args=[
            ],
            out_args=[
                make_data_type('bool'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def forget_stored_ap_credentials(self) -> None:
        "Forgets the stored access point credentials in the robot's memory.\nImplementation status: done."
        await self.send_action(
            3,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def start_ap(self) -> None:
        "Starts the robot's access point.\nImplementation status: done."
        await self.send_action(
            4,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def stop_ap(self) -> None:
        "Stops the robot's access point.\nImplementation status: done."
        await self.send_action(
            5,
            in_args=[
            ],
            out_args=[
            ],
        )
        return None

    async def get_state(self) -> WiFi_State:
        'Returns the current state of the WiFiManager, see WiFiManager::State for more details.\nImplementation status: done.\n:return: state: Current state of the WiFiManager.'
        response = await self.send_action(
            6,
            in_args=[
            ],
            out_args=[
                make_data_type('WiFi::State'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_mode(self) -> WiFi_Mode:
        'Returns the current mode of the WiFiManager, see WiFiManager::Mode for more details.\nImplementation status: done.\n:return: mode: Current mode of the WiFiManager, deduced from the current state.'
        response = await self.send_action(
            7,
            in_args=[
            ],
            out_args=[
                make_data_type('WiFi::Mode'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_ssid(self) -> str:
        'Returns the SSID of the currently connected WiFi network.\nImplementation status: done.\n:return: ssid: The SSID of the currently connected WiFi network.'
        response = await self.send_action(
            8,
            in_args=[
            ],
            out_args=[
                make_data_type('string'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_ip_addr(self) -> str:
        'Returns the IP address of the robot on the currently connected WiFi network.\nImplementation status: done.\n:return: ip_addr: The IP address of the robot.'
        response = await self.send_action(
            9,
            in_args=[
            ],
            out_args=[
                make_data_type('string'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def get_mac_addr(self) -> str:
        'Returns the MAC address of the robot.\nImplementation status: done.\n:return: mac_addr: The MAC address of the robot.'
        response = await self.send_action(
            10,
            in_args=[
            ],
            out_args=[
                make_data_type('string'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return response[0]

    async def scan_ap(self) -> WiFiScanApResult:
        'Scans for available Wi-Fi access points and returns them as a list.\nImplementation status: done.\n:return: nb_aps: The number of access points found.\n:return: aps: An array of WiFi::APDescription structures, each containing the SSID, RSSI, and encryption type of an access point.'
        response = await self.send_action(
            11,
            in_args=[
            ],
            out_args=[
                make_data_type('uint16'),
                make_data_type('WiFi::APDescription[]'),
            ],
        )
        if response is None:
            raise RuntimeError('Action returned no result data')
        return WiFiScanApResult(nb_aps=response[0], aps=response[1])
