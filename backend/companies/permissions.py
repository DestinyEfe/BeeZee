from django.contrib.auth import get_user_model
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import CompanyMember

User = get_user_model()


class IsCompanyAdmin(BasePermission):

    def has_permission(self, request, view):
        return True

    def has_object_permission(self, request, view, obj):
        company = obj.company if isinstance(obj, CompanyMember) else obj
        return CompanyMember.objects.filter(user=request.user, company=company, role=CompanyMember.Role.ADMIN).exists()

class IsCompanyAdminOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.members.filter(user=request.user, role=CompanyMember.Role.ADMIN).exists()

class IsCompanyAdminOrRECRUITER(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.members.filter(
            user=request.user, 
            role__in=[CompanyMember.Role.ADMIN, CompanyMember.Role.RECRUITER]
            ).exists()


class IsEmployer(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == User.Role.EMPLOYER

class IsJobSeeker(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == User.Role.SEEKER