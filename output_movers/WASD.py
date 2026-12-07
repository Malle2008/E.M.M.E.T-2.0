
import sys
import os
import time
import select
import tty
import signal
import termios

from motors import EMMET


robot = EMMET()

speed = 40
key_timeout = 0.8

keys_pressed = {}

current_left = None
current_right = None


def update_motors():

    global current_left, current_right

    now = time.monotonic()

    active_keys = {
        key for key, last_pressed in keys_pressed.items()
        if now - last_pressed < key_timeout
    }

    forward = int("w" in active_keys) - int("s" in active_keys)
    turn = int("d" in active_keys) - int("a" in active_keys)

    speed_left = speed * (forward + turn)
    speed_right = speed * (-forward + turn)

    max_speed = max(abs(speed_left), abs(speed_right))

    if max_speed > 100:
        factor = 100 / max_speed
        speed_left *= factor
        speed_right *= factor

    speed_left = round(speed_left)
    speed_right = round(speed_right)

    if speed_left != current_left:

        if speed_left == 0:
            robot.m_left.stop()
        else:
            robot.m_left.start(speed_left)

        current_left = speed_left

    if speed_right != current_right:

        if speed_right == 0:
            robot.m_right.stop()
        else:
            robot.m_right.start(speed_right)

        current_right = speed_right


def stop():

    global current_left, current_right

    keys_pressed.clear()
    robot.stop()

    current_left = 0
    current_right = 0


def main():

    global speed

    if not sys.stdin.isatty():
        raise RuntimeError("Run this program in an interactive SSH terminal.")

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    print("\nE.M.M.E.T WASD Controller")
    print("-------------------------")
    print("WASD   Move")
    print("SPACE  Stop")
    print("+/-    Change speed")
    print("Q      Quit")
    print(f"\nSpeed: {speed}%")
    print(f"Key timeout: {key_timeout}s")
    print("\nKeyboard auto-repeat is required.")
    print("Keep this terminal focused while driving.\n")

    try:

        signal.signal(signal.SIGHUP, lambda *_: sys.exit(0))
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))

        tty.setcbreak(fd)

        while True:

            readable, _, _ = select.select([sys.stdin], [], [], 0.02)

            if readable:

                data = os.read(fd, 32)

                if not data:
                    break

                for char in data.decode(errors="ignore"):

                    if char.lower() == "q" or char == "\x1b":
                        return

                    elif char == " ":
                        stop()

                    elif char in ("+", "="):
                        speed = min(100, speed + 5)
                        print(f"\rSpeed: {speed}%       ", end="", flush=True)

                    elif char == "-":
                        speed = max(10, speed - 5)
                        print(f"\rSpeed: {speed}%       ", end="", flush=True)

                    elif char.lower() in ("w", "a", "s", "d"):
                        keys_pressed[char.lower()] = time.monotonic()

            update_motors()

    finally:

        stop()
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        robot.stop_all()

        print("\n\nE.M.M.E.T stopped.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        robot.stop_all()
        print("\nE.M.M.E.T stopped.")
