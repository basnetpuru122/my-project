from django.contrib import admin
from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    """Inline admin for cart items"""
    model = CartItem
    extra = 0
    readonly_fields = ['total_price']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Cart Admin"""
    list_display = ['id', 'user', 'session_key', 'total_items', 'subtotal', 'created_at', 'updated_at']
    search_fields = ['user__username', 'session_key']
    list_filter = ['created_at', 'updated_at']
    inlines = [CartItemInline]
    readonly_fields = ['created_at', 'updated_at']
