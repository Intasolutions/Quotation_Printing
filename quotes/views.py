from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Quote, QuoteLineItem
from .serializers import QuoteSerializer, QuoteLineItemSerializer

class QuoteViewSet(viewsets.ModelViewSet):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer

    def get_queryset(self):
        # SECURITY: Dashboard users only see their shop's quotes
        user = self.request.user
        if user.is_anonymous:
            return Quote.objects.none() # Or filter by session if needed, but usually login is required for dashboard
        if user.is_superuser:
            return self.queryset
        return self.queryset.filter(tenant=user.tenant)

    @action(detail=False, methods=['get'], url_path='public/(?P<hash>[^/.]+)', permission_classes=[AllowAny])
    def public_view(self, request, hash=None):
        try:
            # PUBLIC: No tenant filtering based on user, only by hash (End-Client View)
            quote = Quote.objects.get(public_link_hash=hash)
            serializer = self.get_serializer(quote)
            return Response(serializer.data)
        except Quote.DoesNotExist:
            return Response({'error': 'Quote not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'], url_path='public/(?P<hash>[^/.]+)/accept', permission_classes=[AllowAny])
    def accept_quote(self, request, hash=None):
        try:
            quote = Quote.objects.get(public_link_hash=hash)
            quote.status = 'ACCEPTED'
            quote.save()
            print(f"NOTIFICATION: Sent to {quote.tenant.company_name}")
            return Response({'status': 'Quote accepted'}, status=status.HTTP_200_OK)
        except Quote.DoesNotExist:
            return Response({'error': 'Quote not found'}, status=status.HTTP_404_NOT_FOUND)

class QuoteLineItemViewSet(viewsets.ModelViewSet):
    queryset = QuoteLineItem.objects.all()
    serializer_class = QuoteLineItemSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        return self.queryset.filter(quote__tenant=user.tenant)
