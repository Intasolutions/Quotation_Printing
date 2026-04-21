from rest_framework import serializers
from .models import Quote, QuoteLineItem

class QuoteLineItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuoteLineItem
        fields = '__all__'
        read_only_fields = ['calculated_price']

class QuoteSerializer(serializers.ModelSerializer):
    line_items = QuoteLineItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Quote
        fields = '__all__'
        read_only_fields = ['grand_total', 'public_link_hash']
