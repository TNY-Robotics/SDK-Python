from __future__ import annotations

import asyncio
import logging
import struct
from enum import IntEnum
from typing import Any, Dict, Optional

import websockets
from websockets.exceptions import ConnectionClosed


_LOGGER = logging.getLogger(__name__)
_HEADER_SIZE = 7


class Type(IntEnum):
    REQUEST = 1
    RESPONSE = 2
    EVENT = 3


class Status(IntEnum):
    OK = 0
    UNKNOWN_ERROR = 1
    UNKNOWN_MODULE = 2
    UNKNOWN_ACTION = 3
    INVALID_ARGS = 4
    INVALID_STATE = 5
    NOT_FOUND = 6
    FAILURE = 7
    NOT_IMPLEMENTED = 8


class RequestError(Exception):
    def __init__(self, status: Status | int):
        try:
            self.status: Status | int = Status(status)
        except ValueError:
            self.status = status
        message = self.status.name if isinstance(self.status, Status) else str(status)
        super().__init__(f"Request error: {message}")


class Protocol:
    def __init__(self, ip: str, port: int, request_timeout: float = 2.0):
        if not 0 <= port <= 0xFFFF:
            raise ValueError("Port must be between 0 and 65535")
        if request_timeout <= 0:
            raise ValueError("Request timeout must be greater than zero")
        self.ip = ip
        self.port = port
        self.request_timeout = request_timeout
        self.ws: Any = None
        self._msg_id_counter = 0
        self.pending_requests: Dict[int, asyncio.Future[bytes]] = {}
        self._receive_task: Optional[asyncio.Task[None]] = None

    def _generate_msg_id(self) -> int:
        for _ in range(0x10000):
            self._msg_id_counter = (self._msg_id_counter + 1) & 0xFFFF
            if self._msg_id_counter not in self.pending_requests:
                return self._msg_id_counter
        raise RuntimeError("No available WebSocket message IDs")

    @staticmethod
    def _generate_message_header(
        module_id: int, action_id: int, msg_id: int, length: int
    ) -> bytes:
        return struct.pack(
            "<BHBBH", Type.REQUEST, msg_id, module_id, action_id, length
        )

    @staticmethod
    def _parse_message_header(data: bytes) -> dict[str, Any]:
        if len(data) < _HEADER_SIZE:
            raise ValueError("Invalid message header")

        message_type = Type(data[0])
        msg_id = struct.unpack_from("<H", data, 1)[0]
        payload_length = struct.unpack_from("<H", data, 5)[0]
        header: dict[str, Any] = {
            "type": message_type,
            "msgId": msg_id,
            "length": payload_length,
        }
        if message_type == Type.RESPONSE:
            status_value = struct.unpack_from("<H", data, 3)[0]
            try:
                header["status"] = Status(status_value)
            except ValueError:
                header["status"] = status_value
        else:
            header["moduleId"] = data[3]
            header["actionId"] = data[4]
        return header

    async def _on_message(self, data: bytes) -> None:
        header = self._parse_message_header(data)
        if header["type"] != Type.RESPONSE:
            _LOGGER.warning("Unsupported WebSocket message type %s", header["type"])
            return

        end = _HEADER_SIZE + header["length"]
        if len(data) != end:
            raise ValueError("Response size does not match its declared payload length")

        future = self.pending_requests.pop(header["msgId"], None)
        if future is None or future.done():
            _LOGGER.warning(
                "Received response for unknown message ID %s", header["msgId"]
            )
            return
        if header["status"] == Status.OK:
            future.set_result(data[_HEADER_SIZE:end])
        else:
            future.set_exception(RequestError(header["status"]))

    def _fail_pending_requests(self, error: BaseException) -> None:
        pending = list(self.pending_requests.values())
        self.pending_requests.clear()
        for future in pending:
            if not future.done():
                future.set_exception(error)

    async def _receive_loop(self, websocket: Any) -> None:
        try:
            async for message in websocket:
                if not isinstance(message, bytes):
                    raise TypeError("Expected a binary WebSocket message")
                await self._on_message(message)
        except ConnectionClosed:
            pass
        finally:
            if self.ws is websocket:
                self.ws = None
                self._fail_pending_requests(ConnectionError("WebSocket connection closed"))

    def _receive_task_done(self, task: asyncio.Task[None]) -> None:
        if task.cancelled():
            return
        error = task.exception()
        if error is not None:
            _LOGGER.error(
                "WebSocket receive loop failed",
                exc_info=(type(error), error, error.__traceback__),
            )

    async def connect(self) -> None:
        if self.connected:
            raise RuntimeError("Already connected")
        self.ws = await websockets.connect(f"ws://{self.ip}:{self.port}")
        self._receive_task = asyncio.create_task(self._receive_loop(self.ws))
        self._receive_task.add_done_callback(self._receive_task_done)

    async def disconnect(self) -> None:
        websocket, self.ws = self.ws, None
        task, self._receive_task = self._receive_task, None
        self._fail_pending_requests(ConnectionError("WebSocket connection closed"))
        if task is not None and not task.done():
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass
        if websocket is not None:
            await websocket.close()

    @property
    def connected(self) -> bool:
        return self.ws is not None

    async def send_request(
        self, module_id: int, action_id: int, data: bytes = b""
    ) -> bytes:
        if self.ws is None:
            raise ConnectionError("Not connected")
        if not 0 <= module_id <= 0xFF:
            raise ValueError("Module ID must be between 0 and 255")
        if not 0 <= action_id <= 0xFF:
            raise ValueError("Action ID must be between 0 and 255")
        if len(data) > 0xFFFF:
            raise ValueError("Request payload cannot exceed 65535 bytes")

        msg_id = self._generate_msg_id()
        future = asyncio.get_running_loop().create_future()
        self.pending_requests[msg_id] = future
        message = self._generate_message_header(
            module_id, action_id, msg_id, len(data)
        ) + data
        try:
            await self.ws.send(message)
            return await asyncio.wait_for(future, timeout=self.request_timeout)
        finally:
            self.pending_requests.pop(msg_id, None)
