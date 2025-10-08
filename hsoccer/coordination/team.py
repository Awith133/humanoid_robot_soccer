from __future__ import annotations
from enum import Enum

class Role(str, Enum):
    STRIKER = "striker"
    DEFENDER = "defender"
    GOALIE = "goalie"

def assign_role(player_number: int) -> Role:
    if player_number == 1:
        return Role.GOALIE
    return Role.STRIKER if player_number % 2 == 0 else Role.DEFENDER
