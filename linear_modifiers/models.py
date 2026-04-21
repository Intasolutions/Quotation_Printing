import uuid
from django.db import models
from tenants.models import Tenant

class LinearModifier(models.Model):
    modifier_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name='linear_modifiers')
    name = models.CharField(max_length=255)
    cost_per_linear_unit = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.tenant.company_name})"
