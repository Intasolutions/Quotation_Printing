from django.contrib import admin
from .models import UnitModifier

@admin.register(UnitModifier)
class UnitModifierAdmin(admin.ModelAdmin):
    list_display = ('name', 'tenant', 'unit_price')
    list_filter = ('tenant',)
