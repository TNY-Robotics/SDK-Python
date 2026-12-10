import asyncio
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from extras.api_ref import load_api_ref_file, parse_api_ref_data, save_api_ref_file
from extras.sdk_gen import generate
import tny_robotics
from tny_robotics import (
    ERRORS_BY_NAME,
    JointCalibration_CalibrationStateFlag,
    JointId,
    Version,
    WiFi_APAuthMode,
)
from tny_robotics.core.codec import make_data_type
from tny_robotics.custom_data_types import STRUCT_TYPES
from tny_robotics.core.protocol import Protocol, RequestError, Status, Type
from tny_robotics.modules.system import (
    SystemGetStatisticsResult,
    SystemModule,
    SystemPingResult,
)
from tny_robotics.modules.joint import JointModule
from tny_robotics.modules.wifi import WiFiModule


class FakeProtocol(Protocol):
    def __init__(self, response):
        self.response = response
        self.requests = []

    async def send_request(self, module_id, action_id, data=b""):
        self.requests.append((module_id, action_id, data))
        return self.response


class ImmediateResponseSocket:
    def __init__(self, protocol, status, payload=b""):
        self.protocol = protocol
        self.status = status
        self.payload = payload
        self.messages = []

    async def send(self, message):
        self.messages.append(message)
        msg_id = struct.unpack_from("<H", message, 1)[0]
        response = (
            bytes([Type.RESPONSE])
            + struct.pack("<H", msg_id)
            + struct.pack("<H", self.status)
            + struct.pack("<H", len(self.payload))
            + self.payload
        )
        await self.protocol._on_message(response)


class StubSystemModule(SystemModule):
    def __init__(self, protocol_version: Version):
        self.protocol_version = protocol_version

    async def ping(self) -> SystemPingResult:
        return SystemPingResult(
            protocol_version=self.protocol_version,
            firmware_version=self.protocol_version,
        )


def parse_version(version: str) -> Version:
    major, minor, patch = (int(part) for part in version.split("."))
    return Version(major=major, minor=minor, patch=patch)


class GeneratedSdkTests(unittest.TestCase):
    def test_api_reference_model_round_trips_without_optional_null_fields(self):
        api_ref = parse_api_ref_data(
            {
                "version": "2.0.0",
                "types": [
                    {
                        "type": "enum",
                        "name": "Mode",
                        "desc": "Mode enum",
                        "values": [{"name": "Idle", "desc": "Idle mode"}],
                    },
                    {
                        "type": "struct",
                        "name": "Version",
                        "desc": "Version fields",
                        "fields": [
                            {"name": "major", "type": "uint8", "desc": "Major"}
                        ],
                    },
                ],
                "errors": [],
                "modules": [
                    {
                        "id": "0x00",
                        "name": "system",
                        "actions": [
                            {
                                "id": "0x00",
                                "name": "ping",
                                "desc": "Check connection",
                                "impl": "done",
                                "args": [],
                                "results": [
                                    {
                                        "name": "version",
                                        "type": "Version",
                                        "desc": "Protocol version",
                                    }
                                ],
                            }
                        ],
                    }
                ],
            }
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "api_ref.json"
            save_api_ref_file(path, api_ref)
            self.assertEqual(load_api_ref_file(path), api_ref)

    def test_generator_is_repeatable_and_emits_compilable_sdk_files(self):
        api_ref = parse_api_ref_data(
            {
                "version": "2.0.0",
                "types": [
                    {
                        "type": "struct",
                        "name": "Version",
                        "desc": "Version fields",
                        "fields": [
                            {"name": "major", "type": "uint8", "desc": "Major"}
                        ],
                    }
                ],
                "errors": [],
                "modules": [
                    {
                        "id": "0x00",
                        "name": "system",
                        "actions": [
                            {
                                "id": "0x00",
                                "name": "ping",
                                "desc": "Check connection",
                                "impl": "done",
                                "args": [],
                                "results": [
                                    {
                                        "name": "version",
                                        "type": "Version",
                                        "desc": "Protocol version",
                                    }
                                ],
                            }
                        ],
                    }
                ],
            }
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            package = Path(temp_dir) / "tny_robotics"
            generate(api_ref, package)
            generated_types = (package / "types.py").read_text(encoding="utf-8")
            generated_init = (package / "__init__.py").read_text(encoding="utf-8")
            self.assertIn("class JointId(IntEnum):", generated_types)
            self.assertIn("'JointId',", generated_init)
            first = {
                path.relative_to(package): path.read_bytes()
                for path in package.rglob("*.py")
            }
            manifest = package / "modules" / "_generated_modules.txt"
            manifest.write_text(
                manifest.read_text(encoding="utf-8") + "stale.py\n",
                encoding="utf-8",
            )
            (package / "modules" / "stale.py").write_text(
                "# Auto-generated from api_ref.json. Do not edit.\n",
                encoding="utf-8",
            )
            generate(api_ref, package)
            self.assertFalse((package / "modules" / "stale.py").exists())
            second = {
                path.relative_to(package): path.read_bytes()
                for path in package.rglob("*.py")
            }
            self.assertEqual(first, second)
            for path in package.rglob("*.py"):
                compile(path.read_text(encoding="utf-8"), str(path), "exec")

    def test_joint_id_enum_exposes_firmware_joint_ids(self):
        self.assertEqual(JointId.FrontLeftHipRoll, 0)
        self.assertEqual(JointId.EarRight, 13)
        self.assertEqual(len(JointId), 14)

    def test_joint_calibration_state_supports_attributes_and_mapping_access(self):
        state = asyncio.run(
            JointModule(FakeProtocol(struct.pack("<BfH", 2, 0.75, 0))).get_calibration_state(
                JointId.EarRight
            )
        )
        self.assertEqual(state.flag, JointCalibration_CalibrationStateFlag.CALIBRATED)
        self.assertEqual(state["flag"], state.flag)
        self.assertEqual(state.progress, 0.75)
        self.assertEqual(state["error_id"], 0)
        with self.assertRaises(KeyError):
            state["unknown"]

    def test_statistics_and_nested_structs_support_attributes_and_mapping_access(self):
        response = (
            struct.pack("<fff", 42.5, 12.0, 34.0)
            + struct.pack("<IIII", 100, 25, 200, 50)
        )
        stats = asyncio.run(SystemModule(FakeProtocol(response)).get_statistics())
        self.assertIsInstance(stats, SystemGetStatisticsResult)
        self.assertAlmostEqual(stats.temp_c, 42.5)
        self.assertAlmostEqual(stats.cpu_usage.core0, 12.0)
        self.assertEqual(stats.ram_usage.internal_total, 100)
        self.assertAlmostEqual(stats["cpu_usage"]["core1"], 34.0)
        self.assertEqual(stats["ram_usage"]["psram_used"], 50)
        self.assertEqual(set(stats.keys()), {"temp_c", "cpu_usage", "ram_usage"})

    def test_every_generated_struct_decodes_to_its_typed_model(self):
        for api_name, data_type_class in STRUCT_TYPES.items():
            with self.subTest(api_type=api_name):
                data_type = data_type_class()
                decoded = data_type.from_bytes(data_type.to_bytes(), 0).value
                self.assertIsNotNone(data_type_class.PYTHON_TYPE)
                self.assertIsInstance(decoded, data_type_class.PYTHON_TYPE)

    def test_nested_struct_enum_fixed_array_and_char_array_round_trip(self):
        value = {
            "step_freq_hz": 1.5,
            "duty_factor": 0.6,
            "step_height_m": 0.08,
            "stance_depth_m": 0.02,
            "leg_spread_m": {"x": 0.1, "y": 0.2},
            "gait_type": 1,
        }
        data_type = make_data_type("GaitPlanner::GaitConfig", value)
        decoded = data_type.from_bytes(data_type.to_bytes(), 0).value
        for field in ("step_freq_hz", "duty_factor", "step_height_m", "stance_depth_m"):
            self.assertAlmostEqual(decoded[field], value[field], places=6)
        self.assertAlmostEqual(decoded["leg_spread_m"]["x"], 0.1, places=6)
        self.assertAlmostEqual(decoded["leg_spread_m"]["y"], 0.2, places=6)
        self.assertEqual(decoded["gait_type"].name, "Walk")
        self.assertAlmostEqual(decoded.leg_spread_m.x, 0.1, places=6)
        self.assertEqual(decoded.gait_type.name, "Walk")
        self.assertEqual(
            make_data_type("GaitPlanner::GaitConfig", decoded).to_bytes(),
            data_type.to_bytes(),
        )

        values = list(range(14))
        fixed_array = make_data_type("float32[14]", values)
        self.assertEqual(
            fixed_array.from_bytes(fixed_array.to_bytes(), 0).value,
            [float(value) for value in values],
        )

        chars = make_data_type("char[32]", "robot-net")
        self.assertEqual(chars.from_bytes(chars.to_bytes(), 0).value, "robot-net")

    def test_variable_length_result_array_decodes_last_from_payload(self):
        ssid = b"robot-ap".ljust(32, b"\0")
        response = struct.pack("<H", 1) + struct.pack("<32sbB", ssid, -48, 2)
        protocol = FakeProtocol(response)
        result = asyncio.run(WiFiModule(protocol).scan_ap())
        self.assertEqual(result["nb_aps"], 1)
        self.assertEqual(result["aps"][0]["ssid"], "robot-ap")
        self.assertEqual(result["aps"][0]["rssi"], -48)
        self.assertIs(result["aps"][0]["authmode"], WiFi_APAuthMode.WPA_PSK)

    def test_protocol_uses_v2_seven_byte_header_and_status_codes(self):
        request = Protocol._generate_message_header(3, 5, 0x1234, 2)
        self.assertEqual(request, struct.pack("<BHBBH", Type.REQUEST, 0x1234, 3, 5, 2))
        self.assertEqual(len(request), 7)

        response = (
            bytes([Type.RESPONSE])
            + struct.pack("<H", 0x1234)
            + struct.pack("<H", Status.NOT_IMPLEMENTED)
            + struct.pack("<H", 0)
        )
        header = Protocol._parse_message_header(response)
        self.assertEqual(header["status"], Status.NOT_IMPLEMENTED)
        self.assertEqual(RequestError(0xBEEF).status, 0xBEEF)

    def test_error_names_preserve_multiple_definitions(self):
        definitions = ERRORS_BY_NAME["ModeInitFailed"]
        self.assertGreater(len(definitions), 1)
        self.assertEqual(
            {definition.name for definition in definitions}, {"ModeInitFailed"}
        )

    def test_protocol_request_waits_for_response_and_surfaces_status_error(self):
        protocol = Protocol("192.168.4.1", 5621)
        socket = ImmediateResponseSocket(protocol, Status.OK, b"reply")
        protocol.ws = socket
        response = asyncio.run(protocol.send_request(3, 5, b"args"))
        self.assertEqual(response, b"reply")
        self.assertEqual(socket.messages[0][7:], b"args")
        self.assertEqual(protocol.pending_requests, {})

        protocol = Protocol("192.168.4.1", 5621)
        protocol.ws = ImmediateResponseSocket(protocol, Status.INVALID_ARGS)
        with self.assertRaises(RequestError) as error:
            asyncio.run(protocol.send_request(3, 5))
        self.assertEqual(error.exception.status, Status.INVALID_ARGS)

    def test_ping_returns_named_versions_from_generated_method(self):
        protocol = FakeProtocol(struct.pack("<BBBBBB", 2, 0, 0, 1, 2, 3))
        versions = asyncio.run(SystemModule(protocol).ping())
        self.assertEqual(versions["protocol_version"], {"major": 2, "minor": 0, "patch": 0})
        self.assertEqual(versions["firmware_version"], {"major": 1, "minor": 2, "patch": 3})
        self.assertEqual(protocol.requests, [(0, 0, b"")])

    def test_ssid_read_accepts_only_a_single_trailing_null(self):
        ssid = "test-network"
        response = struct.pack("<H", len(ssid)) + ssid.encode("ascii") + b"\0"
        self.assertEqual(
            asyncio.run(WiFiModule(FakeProtocol(response)).get_ssid()), ssid
        )

        invalid_response = response + b"\x01"
        with self.assertRaisesRegex(ValueError, "unexpected trailing data"):
            asyncio.run(WiFiModule(FakeProtocol(invalid_response)).get_ssid())

    def test_protocol_version_warnings_match_typescript_severity_and_messages(self):
        cases = [
            ("2.0.0", "1.9.9", "\x1b[31m", "older", "Please update the robot's firmware to match the SDK version."),
            ("2.0.0", "3.0.0", "\x1b[31m", "newer", "Please update the SDK to match the robot's firmware version."),
            ("2.1.0", "2.0.9", "\x1b[33m", "older", "Some features may not be available. Please update the robot's firmware to match the SDK version."),
            ("2.0.0", "2.1.0", "\x1b[33m", "newer", "Some features may not be available. Please update the SDK to match the robot's firmware version."),
            ("2.0.2", "2.0.1", "\x1b[33m", "older", "If you encounter issues, please update the robot's firmware to match the SDK version."),
            ("2.0.0", "2.0.1", "\x1b[33m", "newer", "If you encounter issues, please update the SDK to match the robot's firmware version."),
        ]
        import tny_robotics.tny360 as tny360_module

        for sdk_version, robot_version, color, direction, guidance in cases:
            robot = tny_robotics.TNY360()
            robot.system = StubSystemModule(parse_version(robot_version))
            expected = (
                f"PROTOCOL VERSION MISMATCH: Robot protocol version ({robot_version}) "
                f"is {direction} than SDK version ({sdk_version}). {guidance}"
            )
            with patch.object(tny360_module, "API_VERSION", sdk_version):
                with self.assertLogs("tny_robotics.tny360", level="WARNING") as logs:
                    asyncio.run(robot._check_protocol_version())
            self.assertIn(f"{color}{expected}\x1b[0m", logs.output[0])

        robot = tny_robotics.TNY360()
        robot.system = StubSystemModule(parse_version("2.0.0"))
        with patch.object(tny360_module, "_LOGGER") as logger:
            asyncio.run(robot._check_protocol_version())
        logger.warning.assert_not_called()


if __name__ == "__main__":
    unittest.main()
