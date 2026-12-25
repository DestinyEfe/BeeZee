from rest_framework import serializers

from .models import Profiles

class ProfileSerializer(serializers.ModelSerializer):

    user = serializers.CharField(source="user.email", read_only=True)
    first_name = serializers.CharField(source="user.first_name", read_only=True)
    last_name = serializers.CharField(source="user.last_name", read_only=True)

    class Meta:
        model = Profiles

        fields = [
            'id',
            'user',
            'first_name',
            'last_name',
            'profile_picture',
            'phone_number',
            'bio',
            'resume',
            'linkedin_url',
            'portfolio_url',
            'location',
            'years_of_experience',
            'created_at',
            'updated_at'
        ]