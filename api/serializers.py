from rest_framework import serializers
from store.models import Product, Category, ProductImage
from orders.models import Order, OrderItem, Refund, RefundItem


class ProductImageSerializer(serializers.ModelSerializer):
    """Product Image Serializer"""
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text', 'is_primary', 'order']


class CategorySerializer(serializers.ModelSerializer):
    """Category Serializer"""
    products_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'category_type', 'image', 
                  'is_active', 'products_count', 'created_at']
    
    def get_products_count(self, obj):
        return obj.products.filter(is_active=True).count()


class ProductSerializer(serializers.ModelSerializer):
    """Product Serializer"""
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), 
        source='category', 
        write_only=True
    )
    images = ProductImageSerializer(many=True, read_only=True)
    discount_percentage = serializers.ReadOnlyField()
    is_in_stock = serializers.ReadOnlyField()
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'category', 'category_id', 'description', 
                  'short_description', 'price', 'compare_price', 'sku', 'stock',
                  'brand', 'weight', 'dimensions', 'is_active', 'is_featured',
                  'is_bestseller', 'is_new', 'images', 'discount_percentage',
                  'is_in_stock', 'created_at', 'updated_at']
        read_only_fields = ['slug', 'created_at', 'updated_at']


class OrderItemSerializer(serializers.ModelSerializer):
    """Order Item Serializer"""
    class Meta:
        model = OrderItem
        fields = ['id', 'product_name', 'product_sku', 'quantity', 'price', 'total']


class OrderSerializer(serializers.ModelSerializer):
    """Order Serializer"""
    items = OrderItemSerializer(many=True, read_only=True)
    user_email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'order_number', 'user', 'user_email', 'status', 'payment_status',
                  'payment_method', 'billing_full_name', 'billing_email', 'billing_phone',
                  'billing_address', 'billing_city', 'billing_state', 'billing_country',
                  'shipping_full_name', 'shipping_address', 'shipping_city', 
                  'subtotal', 'discount_amount', 'shipping_cost', 'tax_amount', 'total',
                  'items', 'created_at', 'updated_at']
        read_only_fields = ['order_number', 'created_at', 'updated_at']


class RefundItemSerializer(serializers.ModelSerializer):
    """Refund Item Serializer"""
    product_name = serializers.CharField(source='order_item.product_name', read_only=True)
    
    class Meta:
        model = RefundItem
        fields = ['id', 'order_item', 'product_name', 'quantity']


class RefundSerializer(serializers.ModelSerializer):
    """Refund Serializer"""
    items = RefundItemSerializer(many=True, read_only=True)
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    
    class Meta:
        model = Refund
        fields = ['id', 'refund_number', 'order', 'order_number', 'user', 
                  'refund_type', 'reason', 'description', 'amount', 'status',
                  'items', 'created_at', 'updated_at']
        read_only_fields = ['refund_number', 'user', 'created_at', 'updated_at']
