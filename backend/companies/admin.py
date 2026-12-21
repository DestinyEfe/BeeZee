from django.contrib import admin
from .models import Company, CompanyMember

# Register your models here.
admin.site.register([Company, CompanyMember])