from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

class Profiles(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(
        upload_to='users/profiles/',
        null=True,
        blank=True,
    )
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    bio = models.TextField()
    resume = models.FileField(upload_to='applications/resumes/')
    location = models.CharField(max_length=100)
    linkedin_url = models.URLField(blank=True, null=True)
    portfolio_url = models.URLField(blank=True, null=True)
    years_of_experience = models.PositiveIntegerField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

