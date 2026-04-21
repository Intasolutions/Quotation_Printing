from rest_framework import viewsets
from .models import UnitModifier
from .serializers import UnitModifierSerializer

class UnitModifierViewSet(viewsets.ModelViewSet):
    queryset = UnitModifier.objects.all()
    serializer_class = UnitModifierSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        return self.queryset.filter(tenant=user.tenant)
