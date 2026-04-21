from rest_framework import serializers
from .models import BaseMaterial

class BaseMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = BaseMaterial
        fields = '__all__'
