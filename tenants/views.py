from rest_framework import viewsets
from .models import Tenant
from .serializers import TenantSerializer

class TenantViewSet(viewsets.ModelViewSet):
    queryset = Tenant.objects.all()
    serializer_class = TenantSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        # Employees and Owners only see their own shop account details
        return self.queryset.filter(tenant_id=user.tenant_id)
