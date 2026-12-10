# Auto-generated from api_ref.json. Do not edit.
from __future__ import annotations

import asyncio
import logging
from typing import Callable, Dict, List, Literal, Optional

from .api_version import API_VERSION
from .core.protocol import Protocol
from .modules import BodyModule
from .modules import DiagnosticModule
from .modules import ErrorModule
from .modules import FaceModule
from .modules import I2CModule
from .modules import IMUModule
from .modules import JointModule
from .modules import LegModule
from .modules import MotorModule
from .modules import PowerModule
from .modules import SystemModule
from .modules import WiFiModule


_LOGGER = logging.getLogger(__name__)
RobotEvent = Literal['connected', 'disconnected']


class TNY360:
    def __init__(self, ip: str = '192.168.4.1', port: int = 5621):
        self._protocol = Protocol(ip, port)
        self._latency = 0.0
        self._latency_task: Optional[asyncio.Task[None]] = None
        self._events: Dict[RobotEvent, List[Callable[[], None]]] = {
            'connected': [], 'disconnected': []
        }
        self.body = BodyModule(self._protocol)
        self.diagnostic = DiagnosticModule(self._protocol)
        self.error = ErrorModule(self._protocol)
        self.face = FaceModule(self._protocol)
        self.i2c = I2CModule(self._protocol)
        self.imu = IMUModule(self._protocol)
        self.joint = JointModule(self._protocol)
        self.leg = LegModule(self._protocol)
        self.motor = MotorModule(self._protocol)
        self.power = PowerModule(self._protocol)
        self.system = SystemModule(self._protocol)
        self.wifi = WiFiModule(self._protocol)

    def _emit(self, event: RobotEvent) -> None:
        for listener in tuple(self._events[event]):
            listener()

    async def _check_protocol_version(self) -> None:
        version_info = await self.system.ping()
        robot_version = version_info['protocol_version']
        sdk_version = tuple(int(part) for part in API_VERSION.split('.'))
        robot_version_tuple = tuple(
            robot_version[key] for key in ('major', 'minor', 'patch')
        )
        sdk_v_nbr = sdk_version[0] * 10000 + sdk_version[1] * 100 + sdk_version[2]
        robot_v_nbr = robot_version_tuple[0] * 10000 + robot_version_tuple[1] * 100 + robot_version_tuple[2]
        robot_older = robot_v_nbr < sdk_v_nbr
        sdk_older = sdk_v_nbr < robot_v_nbr
        has_major_mismatch = sdk_version[0] != robot_version_tuple[0]
        has_minor_mismatch = sdk_version[1] != robot_version_tuple[1]
        has_patch_mismatch = sdk_version[2] != robot_version_tuple[2]
        robot_version_str = '.'.join(str(part) for part in robot_version_tuple)
        message = None
        message_color = '\x1b[33m'
        if has_major_mismatch:
            if robot_older:
                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is older than SDK version ({API_VERSION}). Please update the robot\'s firmware to match the SDK version.')
            elif sdk_older:
                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is newer than SDK version ({API_VERSION}). Please update the SDK to match the robot\'s firmware version.')
            message_color = '\x1b[31m'
        elif has_minor_mismatch:
            if robot_older:
                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is older than SDK version ({API_VERSION}). Some features may not be available. Please update the robot\'s firmware to match the SDK version.')
            elif sdk_older:
                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is newer than SDK version ({API_VERSION}). Some features may not be available. Please update the SDK to match the robot\'s firmware version.')
        elif has_patch_mismatch:
            if robot_older:
                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is older than SDK version ({API_VERSION}). If you encounter issues, please update the robot\'s firmware to match the SDK version.')
            elif sdk_older:
                message = (f'PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version_str}) is newer than SDK version ({API_VERSION}). If you encounter issues, please update the SDK to match the robot\'s firmware version.')
        if message is not None:
            _LOGGER.warning('%s%s%s', message_color, message, '\x1b[0m')

    async def _latency_loop(self) -> None:
        while self.connected:
            loop = asyncio.get_running_loop()
            start = loop.time()
            try:
                await self.system.ping()
            except Exception:
                _LOGGER.warning('Keepalive ping failed', exc_info=True)
            else:
                latency = (loop.time() - start) * 1000
                self._latency = latency if self._latency == 0 else self._latency * 0.8 + latency * 0.2
            await asyncio.sleep(2.0)

    async def connect(self) -> None:
        await self._protocol.connect()
        try:
            await self._check_protocol_version()
        except BaseException:
            await self._protocol.disconnect()
            raise
        self._emit('connected')
        self._latency_task = asyncio.create_task(self._latency_loop())

    async def disconnect(self) -> None:
        if self._latency_task is not None:
            self._latency_task.cancel()
            try:
                await self._latency_task
            except asyncio.CancelledError:
                pass
            self._latency_task = None
        await self._protocol.disconnect()
        self._emit('disconnected')

    def on(self, event: RobotEvent, listener: Callable[[], None]) -> TNY360:
        if event not in self._events:
            raise ValueError(f'Unsupported robot event: {event}')
        self._events[event].append(listener)
        return self

    @property
    def connected(self) -> bool:
        return self._protocol.connected

    @property
    def ip(self) -> str:
        return self._protocol.ip

    @property
    def port(self) -> int:
        return self._protocol.port

    @property
    def latency(self) -> float:
        return self._latency
