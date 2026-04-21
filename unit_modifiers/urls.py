from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UnitModifierViewSet

router = DefaultRouter()
router.register(r'', UnitModifierViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
