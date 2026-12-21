from django.db import transaction
from rest_framework.exceptions import PermissionDenied

from users.models import User
from .models import Company, CompanyMember

@transaction.atomic
def create_company(*, user, company_data):
    
    if user.role != User.Role.EMPLOYER:
        raise PermissionDenied("Only employers can create companies.")
    
    company = Company.objects.create(**company_data)

    CompanyMember.objects.create(user=user, company=company, role=CompanyMember.Role.ADMIN)

    return company
