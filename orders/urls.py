from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('process-payment/', views.process_payment, name='process_payment'),
    path('order-success/<str:order_number>/', views.order_success, name='order_success'),
    path('refund/<str:order_number>/', views.request_refund, name='request_refund'),
    path('invoice/<str:order_number>/', views.generate_invoice, name='generate_invoice'),
    
    # Payment gateway callbacks
    path('payment/esewa/callback/', views.esewa_callback, name='esewa_callback'),
    path('payment/khalti/callback/', views.khalti_callback, name='khalti_callback'),
    path('payment/connectips/callback/', views.connectips_callback, name='connectips_callback'),
    path('payment/stripe/callback/', views.stripe_callback, name='stripe_callback'),
]
