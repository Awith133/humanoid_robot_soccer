from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

from ..perception.vision import WorldState
from ..locomotion.gait import WalkCommand, approach_ball

@dataclass
class Action:
    walk: Optional[WalkCommand] = None
    kick_power: float = 0.0  # placeholder

def policy(world: WorldState) -> Action:
    """Minimal reactive policy: if we see the ball, walk towards it; otherwise rotate."""
    if world.ball is None:
        return Action(walk=WalkCommand(forward=0.0, lateral=0.0, turn=0.5))
    dx = world.ball.position[0] - world.me.position[0]
    dy = world.ball.position[1] - world.me.position[1]
    return Action(walk=approach_ball(dx, dy))
