from buildhat import Motor
import sys
import tty
import termios
import time


left = Motor("C")
right = Motor("B")

speed = 100

fd = sys.stdin.fileno()
old_settings = termios.tcgetattr(fd)

print("W = Forward")
print("S = Backward")
print("A = Left")
print("D = Right")
print("SPACE = Stop")
print("Q = Quit")

try:
    tty.setcbreak(fd)

    while True:
        key = sys.stdin.read(1).lower()

        if key == "w":
            left.start(-speed)
            right.start(speed)

        elif key == "s":
            left.start(speed)
            right.start(-speed)

        elif key == "a":
            left.start(speed)
            right.start(speed)

        elif key == "d":
            left.start(-speed)
            right.start(-speed)

        elif key == " ":
            left.stop()
            right.stop()
            while abs(left.get_speed()) > 2 or abs(right.get_speed()) > 2:
                time.sleep(0.02)

        elif key == "q":
            break

finally:
    left.stop()
    right.stop()
    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    print("\nStopped.")