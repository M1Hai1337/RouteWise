from django.urls import path

from apps.trips.api import views

app_name = "trips"

urlpatterns = [
    path("health/", views.HealthView.as_view(), name="health"),
    # path("trips/plan/", views.TripPlanView.as_view(), name="trip-plan"),
]
