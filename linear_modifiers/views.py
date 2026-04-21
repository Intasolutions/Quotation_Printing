from rest_framework import viewsets
from .models import LinearModifier
from .serializers import LinearModifierSerializer

class LinearModifierViewSet(viewsets.ModelViewSet):
    queryset = LinearModifier.objects.all()
    serializer_class = LinearModifierSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        return self.queryset.filter(tenant=user.tenant)
