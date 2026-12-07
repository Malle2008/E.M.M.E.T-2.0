
from buildhat import Motor
import math


class EMMET:

    def __init__(self, wheel_dim=80, wheel_spacing=180):

        self.m_left = Motor("C")
        self.m_right = Motor("B")
        self.m_arm = Motor("D")
        self.m_push = Motor("A")

        self.wheel_dim = float(wheel_dim)
        self.wheel_spacing = float(wheel_spacing)

        self.wheel_O = self.wheel_dim * math.pi
        self.deg_per_mm = 360 / self.wheel_O
        self.deg_per_turn = self.wheel_spacing / self.wheel_dim

        self.m_left.plimit(1.0)
        self.m_right.plimit(1.0)
        self.m_arm.plimit(1.0)
        self.m_push.plimit(1.0)

    def _run_drive(self, deg_to_move, speed_left, speed_right, blocking=True):

        self.m_left.run_for_degrees(
            deg_to_move,
            speed_left,
            blocking=False
        )

        self.m_right.run_for_degrees(
            deg_to_move,
            speed_right,
            blocking=blocking
        )

    def fwd(self, mm, speed=50, blocking=True):

        deg_to_move = self.deg_per_mm * abs(mm)

        self._run_drive(
            deg_to_move,
            abs(speed),
            -abs(speed),
            blocking
        )

    def bwd(self, mm, speed=50, blocking=True):

        deg_to_move = self.deg_per_mm * abs(mm)

        self._run_drive(
            deg_to_move,
            -abs(speed),
            abs(speed),
            blocking
        )

    def turn_left(self, degrees, speed=40, blocking=True):

        deg_to_move = self.deg_per_turn * abs(degrees)

        self._run_drive(
            deg_to_move,
            -abs(speed),
            -abs(speed),
            blocking
        )

    def turn_right(self, degrees, speed=40, blocking=True):

        deg_to_move = self.deg_per_turn * abs(degrees)

        self._run_drive(
            deg_to_move,
            abs(speed),
            abs(speed),
            blocking
        )

    def arm(self, degrees, speed=40, blocking=True):

        direction = 1 if degrees >= 0 else -1

        self.m_arm.run_for_degrees(
            abs(degrees),
            abs(speed) * direction,
            blocking=blocking
        )

    def push(self, degrees, speed=40, blocking=True):

        direction = 1 if degrees >= 0 else -1

        self.m_push.run_for_degrees(
            abs(degrees),
            abs(speed) * direction,
            blocking=blocking
        )

    def stop(self):

        self.m_left.stop()
        self.m_right.stop()

    def stop_all(self):

        self.m_left.stop()
        self.m_right.stop()
        self.m_arm.stop()
        self.m_push.stop()

    def coast(self):

        self.m_left.coast()
        self.m_right.coast()
