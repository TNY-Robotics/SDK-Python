# Auto-generated from api_ref.json. Do not edit.
from __future__ import annotations

from enum import IntEnum
from dataclasses import dataclass
from typing import List

from .core.models import StructModel


class ErrorSeverity(IntEnum):
    'Represents the severity level of an error event.'
    # Low level problems (debug infos that would be useful in case of problems)
    Trace = 0
    # When non-critical issues occur that may cause further problems
    Warning = 1
    # When important issues occur that will degrade normal operation
    Error = 2
    # When critical issues occur, and the system should stop to prevent further damage
    Critical = 3


@dataclass(frozen=True, eq=False)
class ErrorEvent(StructModel):
    'Represents an error event that occurred in the system.'
    # The timestamp of the error event in milliseconds since system start.
    timestampMs: int
    # The unique event ID assigned to this error event.
    eventId: int
    # The module ID where the error occurred (see ModuleID).
    module: int
    # The subsystem ID within the module where the error occurred.
    subsystem: int
    # The specific error code within the subsystem.
    code: int
    # The severity level of the error (see ErrorSeverity).
    severity: ErrorSeverity
    # The size of the payload data in bytes.
    payloadSize: int
    # The payload data associated with the error event (up to 32 bytes).
    payload: List[int]


@dataclass(frozen=True, eq=False)
class Vec3f(StructModel):
    'A 3D vector with x, y, z components represented as floats.'
    # The x component of the vector.
    x: float
    # The y component of the vector.
    y: float
    # The z component of the vector.
    z: float


@dataclass(frozen=True, eq=False)
class Vec3i(StructModel):
    'A 3D vector with x, y, z components represented as integers.'
    # The x component of the vector.
    x: int
    # The y component of the vector.
    y: int
    # The z component of the vector.
    z: int


@dataclass(frozen=True, eq=False)
class Vec2f(StructModel):
    'A 2D vector with x, y components represented as floats.'
    # The x component of the vector.
    x: float
    # The y component of the vector.
    y: float


@dataclass(frozen=True, eq=False)
class Vec2i(StructModel):
    'A 2D vector with x, y components represented as integers.'
    # The x component of the vector.
    x: int
    # The y component of the vector.
    y: int


@dataclass(frozen=True, eq=False)
class Quatf(StructModel):
    'A quaternion with x, y, z, w components represented as floats.'
    # The x component of the quaternion.
    x: float
    # The y component of the quaternion.
    y: float
    # The z component of the quaternion.
    z: float
    # The w component of the quaternion.
    w: float


@dataclass(frozen=True, eq=False)
class Transformf(StructModel):
    'A transformation consisting of a position and rotation, represented with float components.'
    # The position component of the transformation.
    position: Vec3f
    # The rotation component of the transformation.
    rotation: Quatf


class Log_Level(IntEnum):
    'Log level enumeration.'
    # Informational messages (default log level).
    Info = 0
    # Warning messages (indicates potential issues).
    Warning = 1
    # Error messages (indicates failures or critical issues).
    Error = 2
    # Debug messages (used for development and debugging, not included in release builds).
    Debug = 3
    # Success messages (indicates successful operations).
    Success = 4


@dataclass(frozen=True, eq=False)
class Log_LineInfo(StructModel):
    'Log line information structure.'
    # Timestamp in milliseconds since boot.
    timestampMs: int
    # Level of the log message (see Log::Level)
    level: Log_Level
    # Indentation level for grouping log messages (used by LOG_SCOPE)
    indent: int
    # Tag of the log message (e.g. module name)
    tag: str
    # The log message content (as a null-terminated string)
    message: str


@dataclass(frozen=True, eq=False)
class CPUUsage(StructModel):
    'Statistics about the CPU usage of the robot.'
    # CPU usage percentage of core 0 (0-100).
    core0: float
    # CPU usage percentage of core 1 (0-100).
    core1: float


@dataclass(frozen=True, eq=False)
class RAMUsage(StructModel):
    "Statistics about the robot's memory usage."
    # Total number of bytes in internal RAM.
    internal_total: int
    # Number of bytes used in internal RAM.
    internal_used: int
    # Total number of bytes in PSRAM.
    psram_total: int
    # Number of bytes used in PSRAM.
    psram_used: int


@dataclass(frozen=True, eq=False)
class IMU_CalibrationData(StructModel):
    'Calibration data for the IMU.'
    # Bias to apply to the raw gyro readings to compensate for drift
    gyro_bias: Vec3f


class Joint_Id(IntEnum):
    'Joint Id enum'
    # Front Left Hip roll joint
    FrontLeftHipRoll = 0
    # Front Left Hip pitch joint
    FrontLeftHipPitch = 1
    # Front Left Knee pitch joint
    FrontLeftKneePitch = 2
    # Back Left Hip roll joint
    BackLeftHipRoll = 3
    # Back Left Hip pitch joint
    BackLeftHipPitch = 4
    # Back Left Knee pitch joint
    BackLeftKneePitch = 5
    # Back Right Hip roll joint
    BackRightHipRoll = 6
    # Back Right Hip pitch joint
    BackRightHipPitch = 7
    # Back Right Knee pitch joint
    BackRightKneePitch = 8
    # Front Right Hip roll joint
    FrontRightHipRoll = 9
    # Front Right Hip pitch joint
    FrontRightHipPitch = 10
    # Front Right Knee pitch joint
    FrontRightKneePitch = 11
    # Left ear joint
    EarLeft = 12
    # Right ear joint
    EarRight = 13
    # Total number of joints
    Count = 14


class JointCalibration_CalibrationStateFlag(IntEnum):
    'Calibration state of a joint.'
    # The joint is not calibrated. Default values used.
    UNCALIBRATED = 0
    # The joint is currently being calibrated (see CalibrationState::progress).
    CALIBRATING = 1
    # The joint is calibrated.
    CALIBRATED = 2
    # An error occurred during calibration (see CalibrationState::error_id).
    ERROR = 3


@dataclass(frozen=True, eq=False)
class JointCalibration_CalibrationState(StructModel):
    'Calibration state of a joint.'
    # Current calibration state of the joint (flag).
    flag: JointCalibration_CalibrationStateFlag
    # Progress of the calibration (0.0 to 1.0).
    progress: float
    # Error event id, only valid if an error occurred.
    error_id: int


@dataclass(frozen=True, eq=False)
class JointCalibration_CalibrationData(StructModel):
    'Calibration data of a motor.'
    # Minimum Duty Cycle value corresponding to the minimum physical position of the motor.
    dc_min: float
    # Maximum Duty Cycle value corresponding to the maximum physical position of the motor.
    dc_max: float
    # Deadband width in Duty Cycle unit.
    dc_deadband: float
    # Feedback value corresponding to the minimum physical position of the motor.
    fb_min: float
    # Feedback value corresponding to the maximum physical position of the motor.
    fb_max: float
    # Feedback noise level in Volt (standard deviation).
    fb_noise: float
    # Latency between command and movement in ms.
    fb_latency_ms: float
    # Flag indicating whether the feedback is inverted or not.
    fb_inverted: bool
    # Maximum velocity of the motor in range/s (range = [max bound - min bound]).
    max_veloc: float
    # Maximum acceleration of the motor in range/s^2 (range = [max bound - min bound]).
    max_accel: float


class ControlMode(IntEnum):
    'The control mode for the robot.'
    # Unknown control mode, used for special cases or errors
    Unknown = 0
    # High-level control mode, using body velocity and pose (body pose)
    Body = 1
    # Medium-level control mode, using legs target position (foot position)
    Legs = 2
    # Low-level control mode, using joints target position (joint angles)
    Joints = 3
    # Hardware-level control mode, using pwm duty cycle for motors (direct control)
    Motors = 4


class GaitPlanner_GaitType(IntEnum):
    'Type of gait to base the movements of.'
    # One leg at a time (safe) [note : duty_factor > 0.75f]
    Creep = 0
    # Two legs at a time (X pattern)
    Walk = 1
    # Two legs at a time (front vs back)
    Run = 2


@dataclass(frozen=True, eq=False)
class GaitPlanner_GaitConfig(StructModel):
    'Configuration parameters for the gait planner.'
    # Step frequency in Hz.
    step_freq_hz: float
    # Duty factor (portion of the gait cycle spent in stance).
    duty_factor: float
    # Step height in meters.
    step_height_m: float
    # Distance pushed by feet into the ground in meters.
    stance_depth_m: float
    # Spread of each leg (X and Y in meters) from body center.
    leg_spread_m: Vec2f
    # Type of gait to base the movements of.
    gait_type: GaitPlanner_GaitType


@dataclass(frozen=True, eq=False)
class Version(StructModel):
    'Version information.'
    # Major version number.
    major: int
    # Minor version number.
    minor: int
    # Patch version number.
    patch: int


class WiFi_APAuthMode(IntEnum):
    'The authentication mode used by a Wi-Fi access point.'
    # No authentication.
    OPEN = 0
    # WEP authentication.
    WEP = 1
    # WPA-PSK authentication.
    WPA_PSK = 2
    # WPA2-PSK authentication.
    WPA2_PSK = 3
    # WPA/WPA2-PSK authentication.
    WPA_WPA2_PSK = 4
    # Enterprise authentication (WPA/WPA2-Enterprise).
    ENTERPRISE = 5
    # WPA2-Enterprise authentication.
    WPA2_ENTERPRISE = 6
    # WPA3-PSK authentication.
    WPA3_PSK = 7
    # WPA2/WPA3-PSK authentication.
    WPA2_WPA3_PSK = 8
    # WAPI-PSK authentication.
    WAPI_PSK = 9
    # OWE authentication.
    OWE = 10
    # WPA3-Enterprise 192-bit authentication.
    WPA3_ENT_192 = 11
    # WPA3-PSK with external authentication.
    WPA3_EXT_PSK = 12
    # WPA3-PSK with external authentication in mixed mode.
    WPA3_EXT_PSK_MIXED_MODE = 13
    # DPP authentication.
    DPP = 14
    # WPA3-Enterprise authentication.
    WPA3_ENTERPRISE = 15
    # WPA2/WPA3-Enterprise authentication.
    WPA2_WPA3_ENTERPRISE = 16


@dataclass(frozen=True, eq=False)
class WiFi_APDescription(StructModel):
    'A description of a Wi-Fi access point.'
    # The SSID of the access point.
    ssid: str
    # The signal strength of the access point.
    rssi: int
    # The authentication mode used by the access point.
    authmode: WiFi_APAuthMode


class WiFi_State(IntEnum):
    'The current state of the WiFiManager.'
    # The WiFiManager is initializing. Will transition to Initialized or Error state after initialization.
    Initializing = 0
    # The WiFiManager is ready to be used, no STA or AP configured.
    Initialized = 1
    # The WiFiManager is in an error state.
    Error = 2
    # The WiFiManager is attempting to connect to an AP. Will transition to Connected or ConnectFailed state after attempting to connect.
    Connecting = 3
    # The WiFiManager is connected to an AP.
    Connected = 4
    # The WiFiManager failed to connect to an AP.
    ConnectFailed = 5
    # The WiFiManager is disconnecting from an AP. Will transition to Initialized state after disconnecting.
    Disconnecting = 6
    # The WiFiManager is starting an AP. Will transition to Started or StartFailed state after attempting to start.
    Starting = 7
    # The WiFiManager has started an AP.
    Started = 8
    # The WiFiManager failed to start an AP.
    StartFailed = 9
    # The WiFiManager is stopping an AP. Will transition to Initialized state after stopping.
    Stopping = 10


class WiFi_Mode(IntEnum):
    'The current mode of the WiFiManager, deduced from the current state.'
    # The WiFiManager is in Station mode. connecting, connected, or disconnecting from an AP (or in failure state).
    STA = 0
    # The WiFiManager is in Access Point mode. Starting, started, or stopping his AP (or in failure state).
    AP = 1
    # The WiFiManager is in an unknown mode, in case of error or uninitialized state.
    None_ = 2


@dataclass(frozen=True, eq=False)
class JointConfig(StructModel):
    'Configuration for a single joint.'
    # Channel index of the motor on the motor driver.
    motor_driver_index: int
    # Channel index of the motor feedback on the analog reader.
    analog_reader_index: int
    # Minimum angle of the joint in radians.
    min_angle_rad: float
    # Maximum angle of the joint in radians.
    max_angle_rad: float
    # Flag indicating whether the joint is inverted or not.
    is_inverted: bool
    # Flag indicating whether the joint has feedback or not.
    has_feedback: bool
    # Flag indicating whether the joint has mechanical stops or not.
    has_mechanical_stops: bool
    # Minimum angle of the joint's mechanical stop in radians.
    min_stop_rad: float
    # Maximum angle of the joint's mechanical stop in radians.
    max_stop_rad: float
    # Maximum velocity of the joint in radians per second.
    max_velocity_rad_s: float
    # Maximum acceleration of the joint in radians per second squared.
    max_acceleration_rad_s2: float


@dataclass(frozen=True, eq=False)
class Face_EyesInfo(StructModel):
    "A structure representing the state of the robot's eyes."
    # The x component of the look vector.
    look_x: float
    # The y component of the look vector.
    look_y: float
    # The skew of the eyes.
    skew: float
    # The size multiplier for the eyes.
    size: float
    # The open ratio of the left eye.
    open_left: float
    # The open ratio of the right eye.
    open_right: float
    # The inner lid ratio of the left eye.
    lid_in_left: float
    # The inner lid ratio of the right eye.
    lid_in_right: float
    # The outer lid ratio of the left eye.
    lid_out_left: float
    # The outer lid ratio of the right eye.
    lid_out_right: float
    # The bottom lid ratio of the left eye.
    lid_bottom_left: float
    # The bottom lid ratio of the right eye.
    lid_bottom_right: float


ENUM_TYPES = {
    'ErrorSeverity': ErrorSeverity,
    'Log::Level': Log_Level,
    'Joint::Id': Joint_Id,
    'JointCalibration::CalibrationStateFlag': JointCalibration_CalibrationStateFlag,
    'ControlMode': ControlMode,
    'GaitPlanner::GaitType': GaitPlanner_GaitType,
    'WiFi::APAuthMode': WiFi_APAuthMode,
    'WiFi::State': WiFi_State,
    'WiFi::Mode': WiFi_Mode,
}

__all__ = [
    'ErrorSeverity',
    'ErrorEvent',
    'Vec3f',
    'Vec3i',
    'Vec2f',
    'Vec2i',
    'Quatf',
    'Transformf',
    'Log_Level',
    'Log_LineInfo',
    'CPUUsage',
    'RAMUsage',
    'IMU_CalibrationData',
    'Joint_Id',
    'JointCalibration_CalibrationStateFlag',
    'JointCalibration_CalibrationState',
    'JointCalibration_CalibrationData',
    'ControlMode',
    'GaitPlanner_GaitType',
    'GaitPlanner_GaitConfig',
    'Version',
    'WiFi_APAuthMode',
    'WiFi_APDescription',
    'WiFi_State',
    'WiFi_Mode',
    'JointConfig',
    'Face_EyesInfo',
]
