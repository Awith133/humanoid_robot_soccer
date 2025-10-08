from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple, Optional

@dataclass
class ObjectState:
    id: str
    position: Tuple[float, float, float]
    velocity: Tuple[float, float, float] = (0.0, 0.0, 0.0)

@dataclass
class WorldState:
    me: ObjectState
    ball: Optional[ObjectState]
    teammates: List[ObjectState]
    opponents: List[ObjectState]

def parse_percepts(sexpr_text: str) -> WorldState:
    """Parse server percepts (S-expr text) into a WorldState.
    NOTE: This is a stub to be filled by the assistant.
    """
    # TODO: real parser
    me = ObjectState(id="me", position=(0.0, 0.0, 0.0))
    ball = ObjectState(id="ball", position=(1.0, 0.0, 0.0))
    return WorldState(me=me, ball=ball, teammates=[], opponents=[])
