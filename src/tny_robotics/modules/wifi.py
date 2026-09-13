from enum import IntEnum
from typing import TypedDict

from ..core.data_types import Bool, StringType, UInt8, UInt16, Int8, CharArray
from ..core.data_reader import DataReader
from ..core.protocol import Flag, Protocol
from ..core.module import Module


class WiFiState(IntEnum):
    Initializing = 0
    Initialized = 1
    Error = 2
    Connecting = 3
    Connected = 4
    ConnectFailed = 5
    Disconnecting = 6
    Starting = 7
    Started = 8
    StartFailed = 9
    Stopping = 10

class WiFiMode(IntEnum):
    None_ = 0
    STA = 1
    AP = 2

class APAuthMode(IntEnum):
    OPEN = 0
    WEP = 1
    WPA_PSK = 2
    WPA2_PSK = 3
    WPA_WPA2_PSK = 4
    ENTERPRISE = 5
    WPA2_ENTERPRISE = 6
    WPA3_PSK = 7
    WPA2_WPA3_PSK = 8
    WAPI_PSK = 9
    OWE = 10
    WPA3_ENT_192 = 11
    WPA3_EXT_PSK = 12
    WPA3_EXT_PSK_MIXED_MODE = 13
    DPP = 14
    WPA3_ENTERPRISE = 15
    WPA2_WPA3_ENTERPRISE = 16

class APDescription(TypedDict):
    ssid: str
    rssi: int
    authmode: APAuthMode

class APScanResult(TypedDict):
    nb_aps: int
    aps: list[APDescription]

class WiFiModule(Module):
    MODULE_ID = 0x10

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def connect_to_ap(self, ssid: str, password: str, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x00, [StringType(ssid), StringType(password)], [], flags)

    async def disconnect_from_ap(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x01, [], [], flags)

    async def has_stored_ap_credentials(self) -> bool:
        res = await self.send_action(0x02, [], [Bool()])
        if res is None:
            raise Exception("Failed to get stored Wi-Fi credentials state")
        return bool(res[0])

    async def forget_stored_ap_credentials(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x03, [], [], flags)

    async def start_ap(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x04, [], [], flags)

    async def stop_ap(self, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x05, [], [], flags)

    async def get_state(self) -> WiFiState:
        res = await self.send_action(0x06, [], [UInt8()])
        if res is None:
            raise Exception("Failed to get Wi-Fi state")
        return WiFiState(res[0])

    async def get_mode(self) -> WiFiMode:
        res = await self.send_action(0x07, [], [UInt8()])
        if res is None:
            raise Exception("Failed to get Wi-Fi mode")
        return WiFiMode(res[0])

    async def get_ssid(self) -> str:
        res = await self.send_action(0x08, [], [StringType()])
        if res is None:
            raise Exception("Failed to get Wi-Fi SSID")
        return str(res[0])

    async def get_ip_addr(self) -> str:
        res = await self.send_action(0x09, [], [StringType()])
        if res is None:
            raise Exception("Failed to get Wi-Fi IP address")
        return str(res[0])

    async def get_mac_addr(self) -> str:
        res = await self.send_action(0x0A, [], [StringType()])
        if res is None:
            raise Exception("Failed to get Wi-Fi MAC address")
        return str(res[0])

    async def scan_ap(self) -> APScanResult:
        response = await self.protocol.send_request(
            self.module_id, 0x0B, b'', Flag.REQUIRE_ACK
        )
        if response is None:
            raise Exception("Failed to scan Wi-Fi access points")

        reader = DataReader(response)
        nb_aps = reader.read(UInt16()).value
        access_points = []
        for _ in range(nb_aps):
            ssid = reader.read(CharArray(32)).value
            rssi = reader.read(Int8()).value
            authmode = APAuthMode(reader.read(UInt8()).value)
            access_points.append({
                'ssid': ssid,
                'rssi': rssi,
                'authmode': authmode,
            })
        return {
            'nb_aps': nb_aps,
            'aps': access_points,
        }