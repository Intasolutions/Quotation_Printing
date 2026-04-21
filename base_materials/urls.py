from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BaseMaterialViewSet

router = DefaultRouter()
router.register(r'', BaseMaterialViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
