from django.contrib.auth import get_user_model
from django.db import models


User = get_user_model()

class Company(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    industry = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200, blank=True)
    website = models.URLField(max_length=200, blank=True)
    logo = models.ImageField(
        upload_to='companies/logo/',
        blank=True
        )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    
    class Meta:
        ordering = ["name"]
        verbose_name_plural = 'companies'

    def __str__(self):
        return self.name

class CompanyMember(models.Model):

    class Role(models.TextChoices):
        ADMIN = "admin", "ADMIN"
        RECRUITER = "recruiter", "RECRUITER"

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='company_memberships')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='members')
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.RECRUITER)


    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'company'], name='unique_company_member')
        ]

    def __str__(self):
        return f"{self.company} | {self.user}"