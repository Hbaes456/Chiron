import wpilib
import math
import commands2
from phoenix6.configs.talon_fx_configs import TalonFXConfiguration
from phoenix6.controls.neutral_out import NeutralOut
from phoenix6.controls.position_voltage import PositionVoltage
from phoenix6.controls.voltage_out import VoltageOut
from phoenix6.hardware.talon_fx import TalonFX
from phoenix6.signals.spn_enums import NeutralModeValue



class MotorSubsystem(commands2.subsystem):
    def __init__(self):
        super().__init__()

        self.motor = TalonFX(1)

        config = TalonFXConfiguration()
        config.motor_output.neutral_mode = NeutralModeValue.BRAKE
        config.slot0.k_p = 0.0
        config.slot0.k_i = 0.0
        config.slot0.k_d = 0.0
        config.slot0.k_s = 0.0
        self.motor.configurator.apply(config)

    def set_position_target(self, rotations:float) -> None:
        target = float(rotations)
        if not math.isfinite(target):
            return

        self.motor.set_control(PositionVoltage(position = target, enable_foc = False))

    def set_voltage(self, volts:float) -> None:
        requested_voltage = float(volts)
        if not math.isfinite(requested_voltage):
            return
        self.motor.set_control(VoltageOut(voltage = requested_voltage, enable_foc = False))

    def stop(self) -> None:
        self.motor.set_control(NeutralOut())