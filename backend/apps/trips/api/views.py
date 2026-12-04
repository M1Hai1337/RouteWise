"""HTTP layer: thin DRF views.

A view only: validates input with an input serializer, calls ONE service,
and returns the result through an output serializer. No business logic here.
"""

from rest_framework.response import Response
from rest_framework.views import APIView


class HealthView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response({"status": "ok"})
