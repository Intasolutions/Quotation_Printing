from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import QuoteViewSet, QuoteLineItemViewSet

router = DefaultRouter()
router.register(r'items', QuoteLineItemViewSet)
router.register(r'', QuoteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
