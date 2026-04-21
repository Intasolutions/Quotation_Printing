from django.contrib import admin
from .models import BaseMaterial

@admin.register(BaseMaterial)
class BaseMaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'tenant', 'cost_per_sqft', 'min_sqft_charge')
    list_filter = ('tenant',)
    search_fields = ('name',)
