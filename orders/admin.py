from django.contrib import admin
from .models import Order, OrderItem, OrderStatusHistory, Refund, RefundItem


class OrderItemInline(admin.TabularInline):
    """Inline admin for order items"""
    model = OrderItem
    extra = 0
    readonly_fields = ['product_name', 'product_sku', 'price', 'quantity', 'total']


class OrderStatusHistoryInline(admin.TabularInline):
    """Inline admin for order status history"""
    model = OrderStatusHistory
    extra = 0
    readonly_fields = ['status', 'changed_by', 'created_at']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Order Admin"""
    list_display = ['order_number', 'user', 'status', 'payment_status', 'payment_method', 'total', 'created_at']
    list_filter = ['status', 'payment_status', 'payment_method', 'created_at']
    search_fields = ['order_number', 'user__username', 'user__email', 'billing_email']
    readonly_fields = ['order_number', 'created_at', 'updated_at']
    inlines = [OrderItemInline, OrderStatusHistoryInline]
    
    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'user', 'status', 'created_at', 'updated_at')
        }),
        ('Billing Information', {
            'fields': ('billing_full_name', 'billing_email', 'billing_phone', 'billing_address',
                      'billing_city', 'billing_state', 'billing_country', 'billing_postal_code')
        }),
        ('Shipping Information', {
            'fields': ('shipping_full_name', 'shipping_phone', 'shipping_address',
                      'shipping_city', 'shipping_state', 'shipping_country', 'shipping_postal_code')
        }),
        ('Order Totals', {
            'fields': ('subtotal', 'discount_amount', 'shipping_cost', 'tax_amount', 'total', 'coupon')
        }),
        ('Payment', {
            'fields': ('payment_method', 'payment_status', 'payment_id')
        }),
        ('Notes', {
            'fields': ('order_notes', 'admin_notes')
        }),
    )
    
    actions = ['mark_as_confirmed', 'mark_as_processing', 'mark_as_shipped', 'mark_as_delivered']
    
    def mark_as_confirmed(self, request, queryset):
        queryset.update(status='confirmed')
        for order in queryset:
            OrderStatusHistory.objects.create(
                order=order,
                status='confirmed',
                changed_by=request.user,
                notes='Status changed by admin'
            )
    mark_as_confirmed.short_description = "Mark selected orders as Confirmed"
    
    def mark_as_processing(self, request, queryset):
        queryset.update(status='processing')
        for order in queryset:
            OrderStatusHistory.objects.create(
                order=order,
                status='processing',
                changed_by=request.user,
                notes='Status changed by admin'
            )
    mark_as_processing.short_description = "Mark selected orders as Processing"
    
    def mark_as_shipped(self, request, queryset):
        queryset.update(status='shipped')
        for order in queryset:
            OrderStatusHistory.objects.create(
                order=order,
                status='shipped',
                changed_by=request.user,
                notes='Status changed by admin'
            )
    mark_as_shipped.short_description = "Mark selected orders as Shipped"
    
    def mark_as_delivered(self, request, queryset):
        queryset.update(status='delivered')
        for order in queryset:
            OrderStatusHistory.objects.create(
                order=order,
                status='delivered',
                changed_by=request.user,
                notes='Status changed by admin'
            )
    mark_as_delivered.short_description = "Mark selected orders as Delivered"


class RefundItemInline(admin.TabularInline):
    """Inline admin for refund items"""
    model = RefundItem
    extra = 0


@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    """Refund Admin"""
    list_display = ['refund_number', 'order', 'user', 'refund_type', 'reason', 'amount', 'status', 'created_at']
    list_filter = ['status', 'refund_type', 'reason', 'created_at']
    search_fields = ['refund_number', 'order__order_number', 'user__username']
    readonly_fields = ['refund_number', 'created_at', 'updated_at']
    inlines = [RefundItemInline]
    
    fieldsets = (
        ('Refund Information', {
            'fields': ('refund_number', 'order', 'user', 'refund_type', 'status', 'created_at', 'updated_at')
        }),
        ('Details', {
            'fields': ('reason', 'description', 'amount')
        }),
        ('Admin', {
            'fields': ('admin_notes', 'approved_by')
        }),
    )
    
    actions = ['approve_refunds', 'reject_refunds']
    
    def approve_refunds(self, request, queryset):
        queryset.update(status='approved', approved_by=request.user)
    approve_refunds.short_description = "Approve selected refunds"
    
    def reject_refunds(self, request, queryset):
        queryset.update(status='rejected')
    reject_refunds.short_description = "Reject selected refunds"
