from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

class Profiles(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    profile_picture = models.ImageField(
        upload_to='users/profiles/',
        null=True,
        blank=True,
    )
    phone_number = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)
    resume = models.FileField(upload_to='applications/resumes/', blank=True)
    location = models.CharField(max_length=100)
    linkedin_url = models.URLField(blank=True)
    portfolio_url = models.URLField(blank=True)
    years_of_experience = models.PositiveIntegerField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Profile'

    def __str__(self):
        return f'{self.user}'

