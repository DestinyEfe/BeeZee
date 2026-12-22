from django.db import models
from django.core.exceptions import ValidationError
from companies.models import Company, CompanyMember

class Job(models.Model):

    class EmploymentType(models.TextChoices):
        FULLTIME = "full_time", "Full-time"
        PARTIME = "part_time", "Part-time"
        INTERNSHIP = "internship", "Internship"
        CONTRACT = "contract", "Contract"
        TEMPORARY = "temporary", "Temporary"

    class WorkplaceType(models.TextChoices):
        REMOTE = "remote", "Remote"
        HYBRID = "hybrid", "Hybrid"
        ONSITE = "onsite", "On-site"

    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    created_by = models.ForeignKey(
        CompanyMember, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True, 
        related_name='created_jobs')
    title = models.CharField(max_length=200)
    description = models.TextField()
    responsibilities = models.TextField(blank=True)
    requirements = models.TextField(blank=True)
    location = models.CharField(max_length=100)
    employment_type = models.CharField(
        max_length=10,
        choices=EmploymentType.choices, 
        default=EmploymentType.FULLTIME)
    workplace_type = models.CharField(
        max_length=6, 
        choices=WorkplaceType.choices, 
        default=WorkplaceType.ONSITE)
    salary = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        null=True, 
        blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.created_by_id and self.company_id:
            if self.created_by.company != self.company:
                raise ValidationError({'created_by': 'The creator must be the member of this job\'s company.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} - {self.company} | {self.created_by}"