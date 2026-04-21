from rest_framework import viewsets
from .models import BaseMaterial
from .serializers import BaseMaterialSerializer

class BaseMaterialViewSet(viewsets.ModelViewSet):
    queryset = BaseMaterial.objects.all()
    serializer_class = BaseMaterialSerializer
    
    def get_queryset(self):
        # SECURITY: Only show materials belonging to the user's shop
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        return self.queryset.filter(tenant=user.tenant)
