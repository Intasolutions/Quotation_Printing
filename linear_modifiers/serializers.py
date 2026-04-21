from rest_framework import serializers
from .models import LinearModifier

class LinearModifierSerializer(serializers.ModelSerializer):
    class Meta:
        model = LinearModifier
        fields = '__all__'
