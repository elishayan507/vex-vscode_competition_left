# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       elishayan                                                    #
# 	Created:      11/20/2026, 7:31:45 PM                                       #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *
from robot_config import *
import functions
is_red_alliance = True

def pre_autonomous():
    """sensor calibrations, reset motor encoders, stop drivetrain motors,
wait for sensor calibrations, set heading
    """
    # ₊˚⊹⁠♡————— ⁠calibrate sensors —————♡⊹⁠˚₊
    imu.calibrate()
    while imu.is_calibrating:
        drivetrain.stop()
        brain.screen.print("Calibrating intertial sensor...")
    # ₊˚⊹⁠♡————— ⁠Reset motor encoders and heading —————♡⊹⁠˚₊
    rmg.set_position(0, DEGREES)
    lmg.set_position(0, DEGREES)
    drivetrain.set_heading(0)
    wrist.set_position(0, DEGREES)
    claw.set_position(0, DEGREES)
    arm.set_position(0, DEGREES)




def autonomous():

    brain.screen.clear_screen()
    brain.screen.print("autonomous code")
    claw.spin_for(FORWARD, 1, SECONDS, wait=False)
    # speed memory variables
    current_drive = 0 
    current_turn = 0
    # set target speed varaible later. for now use 50%
    # set speeds
    drivetrain.set_drive_velocity(50, PERCENT)
    drivetrain.set_turn_velocity(50, PERCENT)
    # ₊˚⊹⁠♡————— ⁠Score preloaded pin —————♡⊹⁠˚₊
    # drive to goal
    drivetrain.drive_for(FORWARD, 8, INCHES)
    #raise arm and wrist while driving
    wrist.spin_to_position(90, DEGREES, wait=False)
    arm.spin_to_position(40, DEGREES, wait=False)

    drivetrain.turn_for(RIGHT, 90, DEGREES)
    drivetrain.drive_for(REVERSE, 5, INCHES)
    
    # drop pin
    claw.spin_for(REVERSE, 1.5, SECONDS)
    #₊˚⊹⁠♡————— Toggle —————♡⊹⁠˚₊
    # bring wrist and arm to starting position
    arm.spin_to_position(0, DEGREES)
    wrist.spin_to_position(0, DEGREES)
    # toggle the toggle
    drivetrain.drive_for(FORWARD, 5, INCHES)
    drivetrain.turn_for(RIGHT, 90, DEGREES)
    drivetrain.drive_for(FORWARD, 8, INCHES)

    
    drivetrain.drive_for(FORWARD, 1, INCHES)
    # ₊˚⊹⁠♡————— ⁠toggle —————♡⊹⁠˚₊
    brain.timer.clear
    drivetrain.set_drive_velocity(45, PERCENT)
    drivetrain.drive(FORWARD)
    wait(20, MSEC)
    drivetrain.stop()
    drivetrain.drive_for(REVERSE, 3, INCHES)
    
    







def user_control():
    brain.screen.clear_screen()
    brain.screen.print("driver control")
    # place driver control in this while loop
    while True:
        wait(20, MSEC)

# create competition instance
comp = Competition(user_control, autonomous)
pre_autonomous()

# actions to do when the program starts
brain.screen.clear_screen()