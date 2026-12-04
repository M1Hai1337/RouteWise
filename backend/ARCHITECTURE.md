# Backend architecture

Django + Django REST Framework, organised as a **layered (clean) architecture**
following the [HackSoft Django Styleguide](https://github.com/HackSoftware/Django-Styleguide)
with **ports & adapters** for third-party APIs.

```
backend/
├── config/                  # Django project: settings, root urls, wsgi/asgi
├── core/                    # cross-cutting code shared by all apps
│   ├── exceptions.py        # ApplicationError, ExternalServiceError, DRF error handler
│   └── http.py              # requests session with timeouts + retries
└── apps/
    └── trips/               # the "weather-aware trip planning" feature
        ├── api/             # HTTP layer   (views, serializers, urls)
        ├── services/        # use cases    (orchestration)
        ├── domain/          # pure logic   (entities, risk, sampling, recommendation)
        ├── integrations/    # adapters     (routing, geocoding, weather providers)
        └── tests/           # mirrors the layers: domain/, services/, api/
```

## Layers and the dependency rule

```
api  ──▶  services  ──▶  domain
               │
               └──▶  integrations ──▶ core.http
```

Dependencies only point **inwards / downwards**:

| Layer | May import | Must NOT import |
|---|---|---|
| `domain/` | Python stdlib only | Django, DRF, requests, integrations, services |
| `integrations/` | `domain` entities, `core` | `api`, `services` |
| `services/` | `domain`, `integrations` (via protocols), `core` | `api` |
| `api/` | `services`, `core` | `integrations` directly, business rules |

### `domain/`: pure business rules
- `entities.py`: frozen `@dataclass`es: `Location`, `Route`, `Checkpoint`,
  `WeatherSample`, `RiskLevel` (an `IntEnum`: LOW=0, MODERATE=1, HIGH=2, SEVERE=3, NO_TRAVEL=4).
- `risk.py`: wind / rain / snow thresholds and load-weight rules → `RiskLevel`
  (the worst of the three conditions, then load rules applied).
- `sampling.py`: split a route polyline into checkpoints every N miles (10/25/50)
  and compute each checkpoint's ETA from departure time + route durations.
- `recommendation.py`: rank routes by: fewest severe miles → fewest high miles →
  lowest average risk → shortest travel time.
- Deterministic, no I/O, 100% unit-tested. Thresholds live in one constants table.

### `integrations/`: adapters to the outside world
- `base.py` defines the **ports** as `typing.Protocol`s: `RoutingProvider`,
  `GeocodingProvider`, `WeatherProvider`.
- One module per provider (e.g. `openrouteservice.py`, `open_meteo.py`) implements a port
  and converts provider JSON into domain entities. Provider JSON never leaks out.
- All HTTP goes through `core.http.build_session()`. Failures raise `ExternalServiceError`.
- Responses that can be reused (geocoding, weather per grid cell + hour) are cached with
  Django's cache framework.
- API keys come from environment variables (`backend/.env`), never from code.

### `services/`: use cases
- Plain functions with keyword-only arguments, e.g.
  `plan_trip(*, origin, destination, departure_at, load_lb, interval_miles, routing, weather) -> TripPlan`.
- Providers are **injected** (passed in as arguments, defaulting to the real adapter), so
  tests use fakes and never hit the network.
- Batch weather requests (one call for many checkpoints) to keep latency low.

### `api/`: HTTP only
- Thin `APIView`s: validate with `<Name>InputSerializer` → call one service →
  return `<Name>OutputSerializer(result).data`.
- All endpoints under `/api/`. Errors use one shape:
  `{"error": {"message": str, "extra": {...}}}` (see `core/exceptions.py`).

## Conventions
- Python ≥ 3.13, type hints everywhere, `ruff check` + `ruff format` must pass.
- Units inside the domain: **miles, mph, inches/hour, pounds, UTC datetimes**.
  Convert provider units at the adapter boundary.
- Tests: `pytest` (`backend/pytest.ini`). Domain rules need table-driven tests covering
  every threshold boundary (e.g. 24.9 / 25 / 34.9 / 35 mph).
- No Django models unless something must be persisted.

## Commands
```bash
docker compose exec backend pytest
docker compose exec backend ruff check . && docker compose exec backend ruff format .
```
