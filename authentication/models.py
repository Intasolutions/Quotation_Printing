from django.contrib.auth.models import AbstractUser
from django.db import models
from tenants.models import Tenant

class User(AbstractUser):
    ROLE_CHOICES = [
        ('OWNER', 'Shop Owner'),
        ('EMPLOYEE', 'Employee'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='OWNER')
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, null=True, blank=True, related_name='users')

    # Ensure unique email and use it as username if desired
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
