from enum import IntEnum
from typing import TypedDict
from ..core.data_types import Float32, UInt8
from ..core.protocol import Flag, Protocol
from ..core.module import Module

class MotorId(IntEnum):
    FrontLeftHipRoll = 0
    FrontLeftHipPitch = 1
    FrontLeftKneePitch = 2
    BackLeftHipRoll = 3
    BackLeftHipPitch = 4
    BackLeftKneePitch = 5
    BackRightHipRoll = 6
    BackRightHipPitch = 7
    BackRightKneePitch = 8
    FrontRightHipRoll = 9
    FrontRightHipPitch = 10
    FrontRightKneePitch = 11
    EarLeft = 12
    EarRight = 13

class MotorCalibrationState(IntEnum):
    Uncalibrated = 0
    Calibrating = 1
    Calibrated = 2
    Error = 3

class MotorCalibrationData(TypedDict):
    dc_min: float # Minimum Duty Cycle value corresponding to the minimum physical position of the motor.
    dc_max: float # Maximum Duty Cycle value corresponding to the maximum physical position of the motor.
    dc_deadband: float # Deadband width in Duty Cycle unit.
    feedback_min: float # Feedback value corresponding to the minimum physical position of the motor.
    feedback_max: float # Feedback value corresponding to the maximum physical position of the motor.
    feedback_noise: float # Feedback noise level in Volt (standard deviation).
    feedback_latency_ms: float # Latency between command and movement in ms.
    feedback_inverted: bool # Flag indicating whether the feedback is inverted or not.
    max_speed: float # Maximum speed of the motor in range/s (range = [max bound - min bound]).

class MotorModule(Module):
    MODULE_ID = 0x06

    def __init__(self, protocol: Protocol):
        super().__init__(self.MODULE_ID, protocol)

    async def set_pwm_duty_cycle(self, motor_id: MotorId, duty_ms: float, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x00, [UInt8(motor_id), Float32(duty_ms)], [], flags)

    async def get_pwm_duty_cycle(self, motor_id: MotorId) -> float:
        res = await self.send_action(0x01, [UInt8(motor_id)], [Float32()])
        if res is None: 
            raise Exception(f"Failed to get PWM duty cycle for motor {motor_id}")
        return float(res[0])

    async def get_calibration_state(self, motor_id: MotorId) -> MotorCalibrationState:
        res = await self.send_action(0x02, [UInt8(motor_id)], [UInt8()])
        if res is None: 
            raise Exception(f"Failed to get calibration state for motor {motor_id}")
        return MotorCalibrationState(res[0])

    async def get_calibration_data(self, motor_id: MotorId):
        res = await self.send_action(0x03, [UInt8(motor_id)], [Float32() for _ in range(7)] + [UInt8()])
        if res is None: raise Exception(f"Failed to get calibration data for motor {motor_id}")
        return MotorCalibrationData(
            dc_min=res[0],
            dc_max=res[1],
            dc_deadband=res[2],
            feedback_min=res[3],
            feedback_max=res[4],
            feedback_noise=res[5],
            feedback_latency_ms=res[6],
            feedback_inverted=bool(res[7]),
            max_speed=res[8]
        )

    async def set_calibration_data(self, motor_id: MotorId, data: MotorCalibrationData, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        in_args = [
            UInt8(motor_id),
            Float32(data['dc_min']),
            Float32(data['dc_max']),
            Float32(data['dc_deadband']),
            Float32(data['feedback_min']),
            Float32(data['feedback_max']),
            Float32(data['feedback_noise']),
            Float32(data['feedback_latency_ms']),
            UInt8(int(data['feedback_inverted'])),
            Float32(data['max_speed'])
        ]
        await self.send_action(0x04, in_args, [], flags)

    async def start_calibration(self, motor_id: MotorId, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x05, [UInt8(motor_id)], [], flags)

    async def stop_calibration(self, motor_id: MotorId, wait_response: bool = False):
        flags = Flag.REQUIRE_ACK if wait_response else Flag.NONE
        await self.send_action(0x06, [UInt8(motor_id)], [], flags)

    async def get_calibration_progress(self, motor_id: MotorId) -> float:
        res = await self.send_action(0x07, [UInt8(motor_id)], [Float32()])
        if res is None: 
            raise Exception(f"Failed to get calibration progress for motor {motor_id}")
        return float(res[0])