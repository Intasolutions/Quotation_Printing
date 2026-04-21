import uuid
from django.db import models
from decimal import Decimal

class Tenant(models.Model):
    MEASUREMENT_CHOICES = [
        ('IMPERIAL', 'Imperial (Inches)'),
        ('METRIC', 'Metric (mm)'),
    ]
    tenant_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company_name = models.CharField(max_length=255)
    global_wastage_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal('1.15'))
    measurement_system = models.CharField(max_length=10, choices=MEASUREMENT_CHOICES, default='IMPERIAL')

    def __str__(self):
        return self.company_name
