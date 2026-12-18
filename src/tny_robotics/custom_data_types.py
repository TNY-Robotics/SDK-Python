# Auto-generated from api_ref.json. Do not edit.
from __future__ import annotations

from typing import Tuple

from .core.data_types import StructDataType


from .types import CPUUsage, ErrorEvent, Face_EyesInfo, GaitPlanner_GaitConfig, IMU_CalibrationData, JointCalibration_CalibrationData, JointCalibration_CalibrationState, JointConfig, Log_LineInfo, Quatf, RAMUsage, Transformf, Vec2f, Vec2i, Vec3f, Vec3i, Version, WiFi_APDescription

class DataType__ErrorEvent(StructDataType):
    'Represents an error event that occurred in the system.'
    PYTHON_TYPE = ErrorEvent
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('timestampMs', 'uint32'),
        ('eventId', 'uint16'),
        ('module', 'uint8'),
        ('subsystem', 'uint8'),
        ('code', 'uint8'),
        ('severity', 'ErrorSeverity'),
        ('payloadSize', 'uint8'),
        ('payload', 'uint8[32]'),
    )


class DataType__Vec3f(StructDataType):
    'A 3D vector with x, y, z components represented as floats.'
    PYTHON_TYPE = Vec3f
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('x', 'float32'),
        ('y', 'float32'),
        ('z', 'float32'),
    )


class DataType__Vec3i(StructDataType):
    'A 3D vector with x, y, z components represented as integers.'
    PYTHON_TYPE = Vec3i
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('x', 'int32'),
        ('y', 'int32'),
        ('z', 'int32'),
    )


class DataType__Vec2f(StructDataType):
    'A 2D vector with x, y components represented as floats.'
    PYTHON_TYPE = Vec2f
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('x', 'float32'),
        ('y', 'float32'),
    )


class DataType__Vec2i(StructDataType):
    'A 2D vector with x, y components represented as integers.'
    PYTHON_TYPE = Vec2i
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('x', 'int32'),
        ('y', 'int32'),
    )


class DataType__Quatf(StructDataType):
    'A quaternion with x, y, z, w components represented as floats.'
    PYTHON_TYPE = Quatf
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('x', 'float32'),
        ('y', 'float32'),
        ('z', 'float32'),
        ('w', 'float32'),
    )


class DataType__Transformf(StructDataType):
    'A transformation consisting of a position and rotation, represented with float components.'
    PYTHON_TYPE = Transformf
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('position', 'Vec3f'),
        ('rotation', 'Quatf'),
    )


class DataType__Log_LineInfo(StructDataType):
    'Log line information structure.'
    PYTHON_TYPE = Log_LineInfo
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('timestampMs', 'uint32'),
        ('level', 'Log::Level'),
        ('indent', 'uint8'),
        ('tag', 'string'),
        ('message', 'string'),
    )


class DataType__CPUUsage(StructDataType):
    'Statistics about the CPU usage of the robot.'
    PYTHON_TYPE = CPUUsage
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('core0', 'float32'),
        ('core1', 'float32'),
    )


class DataType__RAMUsage(StructDataType):
    "Statistics about the robot's memory usage."
    PYTHON_TYPE = RAMUsage
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('internal_total', 'uint32'),
        ('internal_used', 'uint32'),
        ('psram_total', 'uint32'),
        ('psram_used', 'uint32'),
    )


class DataType__IMU_CalibrationData(StructDataType):
    'Calibration data for the IMU.'
    PYTHON_TYPE = IMU_CalibrationData
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('gyro_bias', 'Vec3f'),
    )


class DataType__JointCalibration_CalibrationState(StructDataType):
    'Calibration state of a joint.'
    PYTHON_TYPE = JointCalibration_CalibrationState
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('flag', 'JointCalibration::CalibrationStateFlag'),
        ('progress', 'float32'),
        ('error_id', 'uint16'),
    )


class DataType__JointCalibration_CalibrationData(StructDataType):
    'Calibration data of a motor.'
    PYTHON_TYPE = JointCalibration_CalibrationData
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('dc_min', 'float32'),
        ('dc_max', 'float32'),
        ('dc_deadband', 'float32'),
        ('fb_min', 'float32'),
        ('fb_max', 'float32'),
        ('fb_noise', 'float32'),
        ('fb_latency_ms', 'float32'),
        ('fb_inverted', 'bool'),
        ('max_veloc', 'float32'),
        ('max_accel', 'float32'),
    )


class DataType__GaitPlanner_GaitConfig(StructDataType):
    'Configuration parameters for the gait planner.'
    PYTHON_TYPE = GaitPlanner_GaitConfig
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('step_freq_hz', 'float32'),
        ('duty_factor', 'float32'),
        ('step_height_m', 'float32'),
        ('stance_depth_m', 'float32'),
        ('leg_spread_m', 'Vec2f'),
        ('gait_type', 'GaitPlanner::GaitType'),
    )


class DataType__Version(StructDataType):
    'Version information.'
    PYTHON_TYPE = Version
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('major', 'uint8'),
        ('minor', 'uint8'),
        ('patch', 'uint8'),
    )


class DataType__WiFi_APDescription(StructDataType):
    'A description of a Wi-Fi access point.'
    PYTHON_TYPE = WiFi_APDescription
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('ssid', 'char[32]'),
        ('rssi', 'int8'),
        ('authmode', 'WiFi::APAuthMode'),
    )


class DataType__JointConfig(StructDataType):
    'Configuration for a single joint.'
    PYTHON_TYPE = JointConfig
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('motor_driver_index', 'int32'),
        ('analog_reader_index', 'int32'),
        ('min_angle_rad', 'float32'),
        ('max_angle_rad', 'float32'),
        ('is_inverted', 'bool'),
        ('has_feedback', 'bool'),
        ('has_mechanical_stops', 'bool'),
        ('min_stop_rad', 'float32'),
        ('max_stop_rad', 'float32'),
        ('max_velocity_rad_s', 'float32'),
        ('max_acceleration_rad_s2', 'float32'),
    )


class DataType__Face_EyesInfo(StructDataType):
    "A structure representing the state of the robot's eyes."
    PYTHON_TYPE = Face_EyesInfo
    FIELDS: Tuple[Tuple[str, str], ...] = (
        ('look_x', 'float32'),
        ('look_y', 'float32'),
        ('skew', 'float32'),
        ('size', 'float32'),
        ('open_left', 'float32'),
        ('open_right', 'float32'),
        ('lid_in_left', 'float32'),
        ('lid_in_right', 'float32'),
        ('lid_out_left', 'float32'),
        ('lid_out_right', 'float32'),
        ('lid_bottom_left', 'float32'),
        ('lid_bottom_right', 'float32'),
    )


STRUCT_TYPES = {
    'ErrorEvent': DataType__ErrorEvent,
    'Vec3f': DataType__Vec3f,
    'Vec3i': DataType__Vec3i,
    'Vec2f': DataType__Vec2f,
    'Vec2i': DataType__Vec2i,
    'Quatf': DataType__Quatf,
    'Transformf': DataType__Transformf,
    'Log::LineInfo': DataType__Log_LineInfo,
    'CPUUsage': DataType__CPUUsage,
    'RAMUsage': DataType__RAMUsage,
    'IMU::CalibrationData': DataType__IMU_CalibrationData,
    'JointCalibration::CalibrationState': DataType__JointCalibration_CalibrationState,
    'JointCalibration::CalibrationData': DataType__JointCalibration_CalibrationData,
    'GaitPlanner::GaitConfig': DataType__GaitPlanner_GaitConfig,
    'Version': DataType__Version,
    'WiFi::APDescription': DataType__WiFi_APDescription,
    'JointConfig': DataType__JointConfig,
    'Face::EyesInfo': DataType__Face_EyesInfo,
}

__all__ = [
    'DataType__ErrorEvent',
    'DataType__Vec3f',
    'DataType__Vec3i',
    'DataType__Vec2f',
    'DataType__Vec2i',
    'DataType__Quatf',
    'DataType__Transformf',
    'DataType__Log_LineInfo',
    'DataType__CPUUsage',
    'DataType__RAMUsage',
    'DataType__IMU_CalibrationData',
    'DataType__JointCalibration_CalibrationState',
    'DataType__JointCalibration_CalibrationData',
    'DataType__GaitPlanner_GaitConfig',
    'DataType__Version',
    'DataType__WiFi_APDescription',
    'DataType__JointConfig',
    'DataType__Face_EyesInfo',
]
