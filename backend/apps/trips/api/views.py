"""HTTP layer: thin DRF views.

A view only: validates input with an input serializer, calls ONE service,
and returns the result through an output serializer. No business logic here.
Every view is documented with @extend_schema so it shows up correctly in Swagger.
"""

from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.trips.api.serializers import HealthOutputSerializer


class HealthView(APIView):
    authentication_classes = []
    permission_classes = []

    @extend_schema(
        tags=["system"],
        summary="Health check",
        responses={200: HealthOutputSerializer},
    )
    def get(self, request):
        return Response(HealthOutputSerializer({"status": "ok"}).data)
