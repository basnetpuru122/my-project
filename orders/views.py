from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.conf import settings
from django.core.mail import send_mail
from .models import Order, OrderItem, Refund
from cart.models import Cart
from store.models import Product


@login_required
def checkout(request):
    """Checkout page"""
    try:
        cart = Cart.objects.get(user=request.user)
        if not cart.items.exists():
            messages.warning(request, 'Your cart is empty.')
            return redirect('cart:cart_detail')
    except Cart.DoesNotExist:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')
    
    context = {
        'cart': cart,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def process_payment(request):
    """Process order and payment"""
    if request.method != 'POST':
        return redirect('orders:checkout')
    
    try:
        cart = Cart.objects.get(user=request.user)
        if not cart.items.exists():
            messages.error(request, 'Your cart is empty.')
            return redirect('cart:cart_detail')
    except Cart.DoesNotExist:
        messages.error(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')
    
    # Create order
    order = Order.objects.create(
        user=request.user,
        billing_full_name=request.POST.get('billing_full_name'),
        billing_email=request.POST.get('billing_email'),
        billing_phone=request.POST.get('billing_phone'),
        billing_address=request.POST.get('billing_address'),
        billing_city=request.POST.get('billing_city'),
        billing_state=request.POST.get('billing_state'),
        billing_country=request.POST.get('billing_country', 'Nepal'),
        billing_postal_code=request.POST.get('billing_postal_code'),
        shipping_full_name=request.POST.get('shipping_full_name'),
        shipping_phone=request.POST.get('shipping_phone'),
        shipping_address=request.POST.get('shipping_address'),
        shipping_city=request.POST.get('shipping_city'),
        shipping_state=request.POST.get('shipping_state'),
        shipping_country=request.POST.get('shipping_country', 'Nepal'),
        shipping_postal_code=request.POST.get('shipping_postal_code'),
        subtotal=cart.subtotal,
        total=cart.total,
        payment_method=request.POST.get('payment_method', 'cod'),
    )
    
    # Create order items
    for item in cart.items.all():
        OrderItem.objects.create(
            order=order,
            product=item.product,
            product_name=item.product.name,
            product_sku=item.product.sku,
            quantity=item.quantity,
            price=item.product.price,
        )
        
        # Update stock
        product = item.product
        product.stock -= item.quantity
        product.save()
    
    # Clear cart
    cart.items.all().delete()
    
    # Send confirmation email
    send_mail(
        subject=f'Order Confirmation - {order.order_number}',
        message=f'Thank you for your order! Your order number is {order.order_number}.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[order.billing_email],
        fail_silently=True,
    )
    
    messages.success(request, 'Order placed successfully!')
    return redirect('orders:order_success', order_number=order.order_number)


@login_required
def order_success(request, order_number):
    """Order success page"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    context = {
        'order': order,
    }
    return render(request, 'orders/order_success.html', context)


@login_required
def request_refund(request, order_number):
    """Request refund for an order"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    if request.method == 'POST':
        refund = Refund.objects.create(
            order=order,
            user=request.user,
            refund_type=request.POST.get('refund_type', 'full'),
            reason=request.POST.get('reason'),
            description=request.POST.get('description'),
            amount=order.total,
        )
        
        # Send notification
        send_mail(
            subject=f'Refund Request - {refund.refund_number}',
            message=f'Refund request received for order {order.order_number}.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.BILLING_EMAIL],
            fail_silently=True,
        )
        
        messages.success(request, 'Refund request submitted successfully!')
        return redirect('accounts:order_detail', order_number=order_number)
    
    context = {
        'order': order,
    }
    return render(request, 'orders/refund_request.html', context)


@login_required
def generate_invoice(request, order_number):
    """Generate PDF invoice"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    # Simple HTML invoice for now
    html_content = f"""
    <html>
    <head><title>Invoice - {order.order_number}</title></head>
    <body>
        <h1>A.P. Enterprises Multi Productions & Supplies Company</h1>
        <h2>Invoice</h2>
        <p>Order Number: {order.order_number}</p>
        <p>Date: {order.created_at}</p>
        <p>Customer: {order.billing_full_name}</p>
        <p>Total: NPR {order.total}</p>
    </body>
    </html>
    """
    
    return HttpResponse(html_content, content_type='text/html')


# Payment gateway callbacks
def esewa_callback(request):
    """eSewa payment callback"""
    # TODO: Implement eSewa verification
    return JsonResponse({'status': 'success'})


def khalti_callback(request):
    """Khalti payment callback"""
    # TODO: Implement Khalti verification
    return JsonResponse({'status': 'success'})


def connectips_callback(request):
    """ConnectIPS payment callback"""
    # TODO: Implement ConnectIPS verification
    return JsonResponse({'status': 'success'})


def stripe_callback(request):
    """Stripe payment callback"""
    # TODO: Implement Stripe verification
    return JsonResponse({'status': 'success'})
