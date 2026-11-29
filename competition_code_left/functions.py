
"""   
⋅.˳˳.⋅°˚°⋅.˳˳.⋅°˚°⋅.˳˳.˳˳.⋅°˚°⋅.˳˳.⋅°˚°⋅.˳˳
 ✧ ·˚ ✧ ·˚𝒜ℒℒ ℱ𝒰𝒩𝒞𝒯𝐼𝒪𝒩𝒮 ℋℰℛℰ˚ˑ 𓆡 ͎·˚
⋅.˳˳.⋅°˚°⋅.˳˳.⋅°˚°⋅.˳˳.⋅°˚°⋅.˳˳.⋅⋅.˳˳.⋅°˚°⋅
┊┊┊┊ ➶ 𓆉｡˚ ✧  °  ✧ °               ┊┊┊┊
┊┊┊✧ ⁺    ⁺  ° ✧ °  𓆝 𓆟 𓆞 𓆝 𓆟  ┊┊┊
┊┊ .𓆟 ͎. ｡˚ °  ° ✧°                   ┊┊
┊┊ 𝘴𝘦𝘱𝘦𝘳𝘢𝘵𝘦 𝘧𝘪𝘭𝘦 𝘣𝘤 𝘵𝘩𝘦𝘺 𝘵𝘢𝘬𝘦 𝘶𝘱 𝘵𝘰𝘰 𝘮𝘶𝘤𝘩 𝘳𝘰𝘰𝘮 ┊┊
┊.     ˚   ✧   ✧                       ┊
✩                                      ✩
"""

from vex import *
from robot_config import *


#-------drive speed control function------------
def speed_control(current_speed, target_speed=50, step_limit=5.0):
    """ ♡~⏔⏔⏔⏔⏔⏔╔.·:*¨༺ Speed control ༻¨*:·.╗⏔⏔⏔⏔⏔⏔-~♡
This uses slew rate to control the acceleration
Slew rate: The maximum speed something is allowed to change over time

Note: this can be used for both percent and rpm, just specify it when using set_velocity
Another note: this is used only for the driver control part, not autonomous

· · ───•⋅⊰ Inputs ⊱⋅•─── · ·
current_speed: current controller joystick position
target_speed: where the controller joystick is moved to. THIS IS OPTIONAL, default set to 50
step_limit: how much the motor can accelerate at a time. THIS IS ALSO OPTIONAL, default set to 5.0

How to use:
    current_drive = 0
    current_turn = 0
    while True:
        drive_target = controller_1.axis3.position()
        turn_target = controller_1.axis1.position()
        current_drive = speed_control(current_drive, drive_target, step_limit)
        current_turn = speed_control(current_turn, turn_target, step_limit)
        drivetrain.set_drive_velocity(current_drive, PERCENT)
        drivetrain.set_turn_velocity(current_turn, PERCENT)

(if time i will simplify this code later)
"""
    delta = target_speed - current_speed
    if abs(delta) < step_limit:
        current_speed = target_speed
    elif delta < 0:
        current_speed -= step_limit
    elif delta > 0:
        current_speed += step_limit
        
    return current_speed

def center_to_goal(start_direction, time_limit, tag_id):
    """"♡~⏔⏔⏔⏔⏔⏔╔.·:*¨༺ Finding and centering to target goal ༻¨*:·.╗⏔⏔⏔⏔⏔⏔-~♡

This function turns the robot until it sees the target goal and then centers to it

· · ───•⋅⊰ Inputs ⊱⋅•─── · ·
start_direction: LEFT or RIGHT, whichever way would be closer to the target goal
time_limit: how much time you want it to take aka safety timer
tag_id: the apriltag number id of the target goal

note: this is set to percent, not rpm
note: time is in seconds

How to use:
start turning left until finding goal 7 and centering to it but stop if it takes 
longer than 3 seconds
functions.center_to_goal(LEFT, 3, 7)

    """
    drivetrain.set_drive_velocity(40, PERCENT)
    brain.timer.clear()
    drivetrain.turn(start_direction)

    while brain.timer.time(SECONDS) < time_limit:
        apriltags = aivision.take_snapshot(AiVision.ALL_TAGS)
        for tag in apriltags:
            if tag.id == tag_id:
                goal_x = tag.centerX
                if goal_x > 170:
                    drivetrain.turn(RIGHT)
                elif goal_x < 150:
                    drivetrain.turn(LEFT)
                else:
                    drivetrain.stop()
                    break
                break
        wait(15, MSEC)
    drivetrain.stop()

def drive_to(direction, distance, time_limit, speed=55):
    """♡~⏔⏔⏔⏔⏔⏔╔.·:*¨༺ Driving towards an object until it reaches a certain distance ༻¨*:·.╗⏔⏔⏔⏔⏔⏔-~♡ 
    This function is rly simple so i dont rly need to explain what it does

    · · ───•⋅⊰ Inputs ⊱⋅•─── · ·
    direction: direction to drive
    distance: how far away from the object to stop
    time_limit: maximum time for robot to execute
    speed: velocity

    Note: this is set to percent, not rpm
    Note: time is in seconds

    How to use:
    drive forward until the robot touches the object with a safety timer of 2 seconds
    functions.drive_to(FORWARD, 0, 2)
    """
    drivetrain.drive(direction, speed, PERCENT)
    while dist.object_distance(INCHES) > gap + distance and brain.timer.time(SECONDS) < time_limit:
        wait(20, MSEC)
    drivetrain.stop()