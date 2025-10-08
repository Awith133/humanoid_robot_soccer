from hsoccer.perception.vision import parse_percepts
from hsoccer.agents.baseline import policy

# Dummy percepts string (no real server required)
raw = "(see (ball (pos 1 0 0)))"

world = parse_percepts(raw)
act = policy(world)
print("Action:", act)
