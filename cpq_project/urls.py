from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Modules
    path('api/v1/auth/', include('authentication.urls')),
    path('api/v1/tenants/', include('tenants.urls')),
    path('api/v1/base-materials/', include('base_materials.urls')),
    path('api/v1/linear-modifiers/', include('linear_modifiers.urls')),
    path('api/v1/unit-modifiers/', include('unit_modifiers.urls')),
    path('api/v1/quotes/', include('quotes.urls')),
]
