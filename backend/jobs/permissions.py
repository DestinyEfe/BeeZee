from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import BasePermission, SAFE_METHODS

from companies.models import CompanyMember
from companies.permissions import IsCompanyAdmin
from .models import Job

class CanPostCompanyJob(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        
        return CompanyMember.objects.filter(
            user=request.user,
            company_id=view.kwargs['pk'],
            role__in = [CompanyMember.Role.ADMIN, CompanyMember.Role.RECRUITER]
        ).exists()

class CanUpdateDestroyCompanyJob(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        
        job_id = view.kwargs['pk']
        user = request.user

        try:
            company_member = CompanyMember.objects.get(user=user, company=obj.company)
        except CompanyMember.DoesNotExist:
            raise PermissionDenied("You aren't a member")
        
        is_admin_member = CompanyMember.objects.filter(
            user=user, 
            company=obj.company, 
            role=CompanyMember.Role.ADMIN).exists()
        
        return Job.objects.filter(created_by=company_member, id=job_id).exists() or is_admin_member