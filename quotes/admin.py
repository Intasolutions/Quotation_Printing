from django.contrib import admin
from .models import Quote, QuoteLineItem

class QuoteLineItemInline(admin.TabularInline):
    model = QuoteLineItem
    extra = 1
    readonly_fields = ('calculated_price',)

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('quote_id', 'tenant', 'client_name', 'status', 'grand_total')
    list_filter = ('status', 'tenant')
    search_fields = ('client_name', 'client_email')
    inlines = [QuoteLineItemInline]
    readonly_fields = ('grand_total', 'public_link_hash')
