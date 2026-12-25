from rest_framework.permissions import BasePermission
from .models import Profiles

class IsProfileOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user
        return Profiles.objects.filter(user=user).exists()