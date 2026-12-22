from django.contrib.auth import get_user_model
from django.db import models
from jobs.models import Job

User = get_user_model()

class JobApplicaton(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        REVIEWING = "reviewing", "Reviewing"
        SHORTLISTED = "shortlisted", "Shortlisted"
        REJECTED = "rejected", "Rejected"
        ACCEPTED = "accepted", "Accepted"

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='job_applications')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_applications')
    cover_letter = models.TextField(blank=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    recruiter_notes = models.TextField(blank=True)
    status = models.CharField(
        max_length=11,
        choices = Status.choices,
        default = Status.PENDING
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'job'], name='unique_seeker_application')
        ]