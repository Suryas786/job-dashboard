from rest_framework import serializers
from .models import Job

class JobSerializer(serializers.ModelSerializer):

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["status"] = instance.status.split(",")
        data["category"] = instance.category.split(",")
        return data

    def to_internal_value(self, data):
        data = data.copy()

        if isinstance(data.get("status"), list):
            data["status"] = ",".join(data["status"])

        if isinstance(data.get("category"), list):
            data["category"] = ",".join(data["category"])

        return super().to_internal_value(data)

    class Meta:
        model = Job
        fields = "__all__"
