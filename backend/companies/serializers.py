from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Company, CompanyMember

User = get_user_model()

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company

        fields = [
            'id',
            'name',
            'description',
            'industry',
            'location',
            'website',
            'logo',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

class CompanyMemberSerializer(serializers.ModelSerializer):

    email = serializers.EmailField(source="user.email", read_only=True)
    first_name = serializers.CharField(source="user.first_name", read_only=True)
    last_name = serializers.CharField(source="user.last_name", read_only=True)

    class Meta:
        model = CompanyMember
        fields = ['id', 'first_name', 'last_name','email','company', 'role']


class CompanyMemberAddSerializer(serializers.Serializer):
    email = serializers.EmailField(write_only=True)
    
    class Meta:
        fields = ['email']

    def create(self, validated_data):
        email = validated_data.pop('email')

        try:
            user = User.objects.get(email__iexact=email)

        except User.DoesNotExist:
            raise serializers.ValidationError({"detail":"user with email doesn't exists"})

        company = validated_data['company']

        if CompanyMember.objects.filter(user=user, company=company).exists():
            raise serializers.ValidationError({"detail": "This user is already a member of this company"})
        
        return CompanyMember.objects.create(
            user=user, 
            role=CompanyMember.Role.RECRUITER, 
            **validated_data)

    