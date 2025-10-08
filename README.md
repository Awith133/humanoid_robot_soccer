# Humanoid Soccer (RoboCup 3D Simulation) — Greenfield Scaffold

This repo is a **starter scaffold** for experimenting with humanoid soccer agents targeting the **RoboCup Soccer Simulation 3D League** (SimSpark + rcssserver3d). It’s intentionally minimal and designed to be extended by an AI coding assistant.

## Why this exists
- Gives Codex (or any code-model) a *structured* multi-file project to reason over.
- Bakes in links to the **official rules** so generated code stays aligned with constraints.
- Provides clean seams for swapping sim backends or coordination strategies.

## Pointers to rules (keep these updated annually)
- 3D League overview: https://ssim.robocup.org/3d-simulation/  
- Latest rules index: https://ssim.robocup.org/3d-simulation/3d-rules/  
- 2025 rulebook PDF (Salvador, Brazil): https://ssim.robocup.org/wp-content/uploads/2025/04/Rules_RoboCupSim3D2025.pdf

> If those links change, update `docs/rules.md` and this README.

## Project layout
```
humanoid_soccer/
├── README.md
├── pyproject.toml
├── requirements.txt
├── LICENSE
├── .gitignore
├── docs/
│   ├── rules.md
│   └── architecture.md
├── hsoccer/
│   ├── __init__.py
│   ├── config/
│   │   └── default.yaml
│   ├── sim/              # adapters to SimSpark/rcssserver3d (network protocol stubs)
│   │   ├── __init__.py
│   │   ├── server_api.py
│   │   └── protocol.md
│   ├── perception/
│   │   ├── __init__.py
│   │   └── vision.py
│   ├── locomotion/
│   │   ├── __init__.py
│   │   └── gait.py
│   ├── coordination/
│   │   ├── __init__.py
│   │   └── team.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── baseline.py
│   └── cli.py
├── examples/
│   ├── run_baseline.py
│   └── notebooks/ (placeholder)
└── tests/
    ├── test_imports.py
    └── test_baseline_agent.py
```

## Quickstart
```bash
# (Optional) create venv
python -m venv .venv && source .venv/bin/activate

pip install -e .

# smoke tests
pytest -q

# run a stub example (no SimSpark required yet)
python examples/run_baseline.py
```

## Next steps
- Implement socket I/O in `hsoccer/sim/server_api.py` for rcssserver3d (LISP-like S-expr messages).
- Flesh out `perception/vision.py` to parse percepts to a world state.
- Implement a simple finite-state *kicker* in `agents/baseline.py`.
- Add team strategy in `coordination/team.py` (roles: striker, defender, goalie).
- Start wiring to real server; keep rulebook constraints in docstrings.

---

*This scaffold is MIT-licensed and intentionally simple for rapid iteration.*
