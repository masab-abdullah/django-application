from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    MANAGER = "manager"
    EMPLOYEE = "employee"

    ROLE_CHOICES = [
        (MANAGER, "Manager"),
        (EMPLOYEE, "Employee"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=EMPLOYEE,
    )