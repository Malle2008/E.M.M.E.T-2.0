from motors import EMMET
import time
robot = EMMET()

robot.fwd(300, speed=35)
time.sleep(3)
robot.bwd(300, speed=35)
time.sleep(3)
robot.turn_left(90, speed=35)
time.sleep(3)
robot.turn_right(180, speed=35)

#robot.arm(90)
#robot.push(-180)

robot.stop_all()