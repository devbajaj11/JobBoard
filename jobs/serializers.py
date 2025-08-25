from rest_framework import serializers
from .models import Job, Application

class JobSerializer(serializers.ModelSerializer):
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Job
        fields = ["id", "title", "description", "location", "created_at", "created_by"]

class ApplicationSerializer(serializers.ModelSerializer):
    candidate = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Application
        fields = ["id", "job", "candidate", "cover_letter", "created_at"]
        read_only_fields = ["candidate", "created_at"]
