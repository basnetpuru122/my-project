from rest_framework import viewsets, filters, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from store.models import Product, Category
from orders.models import Order, Refund
from .serializers import (
    ProductSerializer, CategorySerializer, OrderSerializer, RefundSerializer
)


class ProductViewSet(viewsets.ModelViewSet):
    """
    API endpoint for products
    Supports CRUD operations, filtering, searching, and ordering
    """
    queryset = Product.objects.filter(is_active=True).prefetch_related('images', 'category')
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'sku']
    ordering_fields = ['created_at', 'price', 'name']
    ordering = ['-created_at']
    
    def get_permissions(self):
        """Allow read-only for non-authenticated users"""
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured products"""
        featured_products = self.queryset.filter(is_featured=True)[:8]
        serializer = self.get_serializer(featured_products, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def bestsellers(self, request):
        """Get bestseller products"""
        bestsellers = self.queryset.filter(is_bestseller=True)[:8]
        serializer = self.get_serializer(bestsellers, many=True)
        return Response(serializer.data)


class CategoryViewSet(viewsets.ModelViewSet):
    """
    API endpoint for categories
    """
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    lookup_field = 'slug'
    
    def get_permissions(self):
        """Allow read-only for non-authenticated users"""
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class OrderViewSet(viewsets.ModelViewSet):
    """
    API endpoint for orders
    Users can only see their own orders
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['created_at', 'total']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Return orders for the current user, or all orders for admins"""
        user = self.request.user
        if user.is_staff:
            return Order.objects.all().prefetch_related('items')
        return Order.objects.filter(user=user).prefetch_related('items')
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAdminUser])
    def update_status(self, request, pk=None):
        """Update order status (admin only)"""
        order = self.get_object()
        new_status = request.data.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            serializer = self.get_serializer(order)
            return Response(serializer.data)
        return Response({'error': 'Invalid status'}, status=400)


class RefundViewSet(viewsets.ModelViewSet):
    """
    API endpoint for refunds
    Users can create and view their own refunds
    """
    serializer_class = RefundSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Return refunds for the current user, or all refunds for admins"""
        user = self.request.user
        if user.is_staff:
            return Refund.objects.all().prefetch_related('items')
        return Refund.objects.filter(user=user).prefetch_related('items')
    
    def perform_create(self, serializer):
        """Set the user when creating a refund"""
        serializer.save(user=self.request.user)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAdminUser])
    def approve(self, request, pk=None):
        """Approve refund request (admin only)"""
        refund = self.get_object()
        refund.status = 'approved'
        refund.approved_by = request.user
        refund.save()
        serializer = self.get_serializer(refund)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAdminUser])
    def reject(self, request, pk=None):
        """Reject refund request (admin only)"""
        refund = self.get_object()
        refund.status = 'rejected'
        refund.admin_notes = request.data.get('notes', '')
        refund.save()
        serializer = self.get_serializer(refund)
        return Response(serializer.data)
