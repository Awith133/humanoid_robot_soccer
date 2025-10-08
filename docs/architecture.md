# Architecture Notes (v0)

This scaffold separates **simulation I/O**, **perception**, **locomotion**, **agent logic**, and **team coordination**.

```
(rcssserver3d) <—> sim/server_api.py  ---> perception/vision.py ---> agents/baseline.py
                                         \-> locomotion/gait.py    \-> coordination/team.py
```

- **sim/server_api.py**: TCP connection, S-expression encoding/decoding, codec for perceptors/effectors.
- **perception/vision.py**: parses incoming percepts into a structured `WorldState` (players, ball, goals).
- **locomotion/gait.py**: tiny API for walk/turn/kick parameterization (actual control deferred).
- **agents/baseline.py**: finite-state reactive policy (search → approach → kick).
- **coordination/team.py**: very simple role assignment; plug in Zenoh later if allowed by rules.

> When integrating with real server, enforce rulebook constraints on:
> - per-cycle command budgets
> - message size & frequency
> - agent-to-agent comms limits
