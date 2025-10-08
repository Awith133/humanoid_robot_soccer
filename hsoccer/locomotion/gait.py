from __future__ import annotations
from dataclasses import dataclass

@dataclass
class WalkCommand:
    forward: float  # m/s
    lateral: float  # m/s
    turn: float     # rad/s

def approach_ball(dx: float, dy: float) -> WalkCommand:
    """Very crude proportional controller towards ball displacement in robot frame."""
    kf, kl, kt = 0.5, 0.3, 1.0
    return WalkCommand(forward=kf*dx, lateral=kl*dy, turn=kt*0.0)
