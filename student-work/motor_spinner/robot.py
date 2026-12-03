import wpilib
from motor_subsystem import motor_subsystem


class Robot(wpilib.TimedRobot):
    def robotInit(self):
        self.motor_subsystem = motor_subsystem.MotorSubsystem()


