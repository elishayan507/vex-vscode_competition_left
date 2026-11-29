""" ROBOT MOTORS AND DRIVETRAIN SETUP
PUT ANY INITIAL SETUP STUFF THAT WILL REMAIN THE SAME THROUGHOUT HERE
"""
from vex import *
import math
brain = Brain()
controller = Controller()

# distance between distance sensor and front of drivetrian(INCHES)
gap = 2.5
# sensors
imu = Inertial(Ports.PORT11)
dist = Distance(Ports.PORT8)
aivision = AiVision(Ports.PORT20)
# drivetrain
motor1 = Motor(Ports.PORT1, True)
motor2 = Motor(Ports.PORT2, True)
motor9 = Motor(Ports.PORT9, True)
motor10 = Motor(Ports.PORT10, True)
rmg = MotorGroup(motor1, motor9)
lmg = MotorGroup(motor2, motor10)
drivetrain = SmartDrive(lmg, rmg, imu, (2.75 * math.pi), 8, 13, INCHES, 1000/1)
drivetrain.set_stopping(COAST)
# claw wrist
wrist = Motor(Ports.PORT7)
wrist.set_stopping(HOLD)
# intake
intake = Motor(Ports.PORT6)
intake.set_velocity(100, PERCENT)
# claw motor
claw = Motor(Ports.PORT5)
claw.set_velocity(100, PERCENT)
claw.set_stopping(HOLD)
# arm
leftArm = Motor(Ports.PORT3, GearSetting.RATIO_36_1, True)
rightArm = Motor(Ports.PORT4, GearSetting.RATIO_36_1, False)
arm = MotorGroup(leftArm, rightArm)
arm.set_velocity(60, PERCENT)
arm.set_stopping(HOLD)

