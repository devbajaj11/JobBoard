from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        CANDIDATE = "candidate", "Candidate"
        RECRUITER = "recruiter", "Recruiter"

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.CANDIDATE)

    def is_candidate(self):
        return self.role == self.Roles.CANDIDATE

    def is_recruiter(self):
        return self.role == self.Roles.RECRUITER
