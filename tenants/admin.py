from django.contrib import admin
from .models import Tenant

@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'tenant_id', 'global_wastage_percentage', 'measurement_system')
    search_fields = ('company_name',)
