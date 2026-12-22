from rest_framework import serializers

from .models import Job

class JobSerializer(serializers.ModelSerializer):
    company = serializers.CharField(source="company.name", read_only=True)
    created_by = serializers.CharField(source="created_by.user.email", read_only=True)

    class Meta:
        model = Job
        fields = [
            'title',
            'description',
            'responsibilities',
            'requirements',
            'employment_type',
            'workplace_type',
            'salary',
            'location',
            'company',
            'created_by'
        ]
