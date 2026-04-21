import uuid
from django.db import models
from decimal import Decimal
from tenants.models import Tenant

class BaseMaterial(models.Model):
    material_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name='base_materials')
    name = models.CharField(max_length=255)
    cost_per_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    min_sqft_charge = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('3.00'))

    def __str__(self):
        return f"{self.name} ({self.tenant.company_name})"
