"""Pure domain logic: NO Django, NO HTTP, NO I/O.

- entities.py        dataclasses (Route, Checkpoint, WeatherSample, RiskLevel...)
- risk.py            wind/rain/snow thresholds + load rules -> RiskLevel
- sampling.py        checkpoints every N miles along a polyline + ETA per checkpoint
- recommendation.py  pick best route (severe miles, high miles, avg risk, time)

Everything here is deterministic and covered by unit tests.
"""
