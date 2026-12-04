"""Adapters to third-party APIs (routing, geocoding, weather).

- base.py      Protocols (ports) the services depend on
- <provider>.py concrete adapters (e.g. openrouteservice.py, open_meteo.py)

Adapters translate provider responses into domain entities, so the rest of the
app never sees provider-specific JSON. All HTTP goes through core.http.
"""
