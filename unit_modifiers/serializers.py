from rest_framework import serializers
from .models import UnitModifier

class UnitModifierSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnitModifier
        fields = '__all__'
