import uuid
from django.db import models
from decimal import Decimal
from tenants.models import Tenant
from base_materials.models import BaseMaterial
from linear_modifiers.models import LinearModifier
from unit_modifiers.models import UnitModifier

class Quote(models.Model):
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('SENT', 'Sent'),
        ('VIEWED', 'Viewed'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
    ]
    quote_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name='quotes')
    client_name = models.CharField(max_length=255)
    client_email = models.EmailField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='DRAFT')
    grand_total = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    public_link_hash = models.CharField(max_length=100, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.public_link_hash:
            self.public_link_hash = uuid.uuid4().hex
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Quote {self.quote_id} for {self.client_name}"

class QuoteLineItem(models.Model):
    line_item_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    quote = models.ForeignKey(Quote, on_delete=models.CASCADE, related_name='line_items')
    
    dim_x = models.DecimalField(max_digits=10, decimal_places=4)
    dim_y = models.DecimalField(max_digits=10, decimal_places=4)
    
    base_material = models.ForeignKey(BaseMaterial, on_delete=models.PROTECT)
    linear_modifier = models.ForeignKey(LinearModifier, on_delete=models.PROTECT, null=True, blank=True)
    unit_modifiers = models.ManyToManyField(UnitModifier, blank=True)
    calculated_price = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))

    def save(self, *args, **kwargs):
        # We import here to avoid circular imports if services import models
        from .services import PricingService
        
        # 1. First save to ensure ManyToMany relations and IDs exist
        super().save(*args, **kwargs)
        
        # 2. Use the Service to calculate the price
        self.calculated_price = PricingService.calculate_line_item_price(self)
        
        # 3. Save the calculated price only
        super().save(update_fields=['calculated_price'])
        
        # 4. Trigger quote-level total update
        PricingService.update_quote_total(self.quote)

    def __str__(self):
        return f"Line item for {self.quote.client_name}"
