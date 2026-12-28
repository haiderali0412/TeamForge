
from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=100)
    college = models.CharField(max_length=150)
    department = models.CharField(max_length=100)
    skills = models.TextField()
    bio = models.TextField(blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    def __str__(self):
        return self.user.username


# Create your models here.
