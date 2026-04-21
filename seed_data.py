import os
import django
import uuid
from decimal import Decimal

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cpq_project.settings')
django.setup()

from tenants.models import Tenant
from base_materials.models import BaseMaterial
from linear_modifiers.models import LinearModifier
from unit_modifiers.models import UnitModifier
from quotes.models import Quote, QuoteLineItem

def seed():
    # 1. Create a Tenant
    tenant, created = Tenant.objects.get_or_create(
        company_name="Crystal Clear Glass Co.",
        defaults={
            'global_wastage_percentage': Decimal('1.15'),
            'measurement_system': 'IMPERIAL'
        }
    )
    print(f"Tenant: {tenant.company_name} (ID: {tenant.tenant_id})")

    # 2. Create Base Materials
    clear_glass, _ = BaseMaterial.objects.get_or_create(
        tenant=tenant,
        name="3/8 inch Clear Tempered",
        defaults={
            'cost_per_sqft': Decimal('15.00'),
            'min_sqft_charge': Decimal('3.00')
        }
    )

    # 3. Create Linear Modifiers
    flat_polish, _ = LinearModifier.objects.get_or_create(
        tenant=tenant,
        name="Flat Polish",
        defaults={'cost_per_linear_unit': Decimal('0.50')}
    )

    # 4. Create Unit Modifiers
    hinge_kit, _ = UnitModifier.objects.get_or_create(
        tenant=tenant,
        name="Matte Black Shower Hinges (Pair)",
        defaults={'unit_price': Decimal('120.00')}
    )
    
    handle, _ = UnitModifier.objects.get_or_create(
        tenant=tenant,
        name="Chrome Back-to-Back Handle",
        defaults={'unit_price': Decimal('45.00')}
    )

    # 5. Create a Sample Quote
    quote = Quote.objects.create(
        tenant=tenant,
        client_name="John Doe",
        client_email="john@example.com",
        status="DRAFT"
    )
    
    # 6. Add a Line Item (34" x 72" door)
    line_item = QuoteLineItem.objects.create(
        quote=quote,
        dim_x=Decimal('34.0'),
        dim_y=Decimal('72.0'),
        base_material=clear_glass,
        linear_modifier=flat_polish
    )
    line_item.unit_modifiers.add(hinge_kit, handle)
    line_item.save() # Triggers calculation

    print(f"Sample Quote Created!")
    print(f"Total: ${quote.grand_total}")
    print(f"Public Link Hash: {quote.public_link_hash}")

if __name__ == "__main__":
    seed()
