"""Input / output serializers for the trips API.

Convention: <Name>InputSerializer validates request data,
<Name>OutputSerializer shapes the response. Serializers never call services.
They also define the OpenAPI schema shown in Swagger (/api/docs/).
"""

from rest_framework import serializers


class HealthOutputSerializer(serializers.Serializer):
    status = serializers.CharField(help_text="Always `ok` when the API is up.")
