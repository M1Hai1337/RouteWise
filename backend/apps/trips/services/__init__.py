"""Application services: orchestrate domain logic + integrations (use cases).

Example: plan_trip(origin, destination, departure_at, load_lb) -> TripPlan
Services receive their integrations as arguments (dependency injection), so
tests can pass fakes instead of calling real APIs.
"""
