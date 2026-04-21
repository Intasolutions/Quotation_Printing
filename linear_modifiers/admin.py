from django.contrib import admin
from .models import LinearModifier

@admin.register(LinearModifier)
class LinearModifierAdmin(admin.ModelAdmin):
    list_display = ('name', 'tenant', 'cost_per_linear_unit')
    list_filter = ('tenant',)
