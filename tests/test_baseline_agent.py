from hsoccer.perception.vision import WorldState, ObjectState
from hsoccer.agents.baseline import policy

def test_policy_moves_towards_ball():
    me = ObjectState(id="me", position=(0.0, 0.0, 0.0))
    ball = ObjectState(id="ball", position=(1.0, 0.0, 0.0))
    ws = WorldState(me=me, ball=ball, teammates=[], opponents=[])
    act = policy(ws)
    assert act.walk is not None
    assert act.walk.forward > 0.0
