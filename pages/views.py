from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Page, Banner, ContactMessage, ManpowerApplication, CompanyInfo, Testimonial, TeamMember
from store.models import Product, Category


def home(request):
    """Homepage view"""
    banners = Banner.objects.filter(is_active=True).order_by('order')[:5]
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
    categories = Category.objects.filter(is_active=True)[:6]
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')[:6]
    
    context = {
        'banners': banners,
        'featured_products': featured_products,
        'categories': categories,
        'testimonials': testimonials,
    }
    return render(request, 'pages/home.html', context)


def about(request):
    """About Us page"""
    try:
        page = Page.objects.get(page_type='about', is_active=True)
    except Page.DoesNotExist:
        page = None
    
    context = {'page': page}
    return render(request, 'pages/about.html', context)


def import_page(request):
    """Import products page"""
    try:
        page = Page.objects.get(page_type='import', is_active=True)
    except Page.DoesNotExist:
        page = None
    
    products = Product.objects.filter(
        category__category_type='import',
        is_active=True
    ).select_related('category')[:12]
    
    context = {
        'page': page,
        'products': products,
    }
    return render(request, 'pages/import.html', context)


def export_page(request):
    """Export products page"""
    try:
        page = Page.objects.get(page_type='export', is_active=True)
    except Page.DoesNotExist:
        page = None
    
    products = Product.objects.filter(
        category__category_type='export',
        is_active=True
    ).select_related('category')[:12]
    
    context = {
        'page': page,
        'products': products,
    }
    return render(request, 'pages/export.html', context)


def productions(request):
    """Our Productions page"""
    try:
        page = Page.objects.get(page_type='productions', is_active=True)
    except Page.DoesNotExist:
        page = None
    
    products = Product.objects.filter(
        category__category_type='production',
        is_active=True
    ).select_related('category')[:12]
    
    context = {
        'page': page,
        'products': products,
    }
    return render(request, 'pages/productions.html', context)


def supplies(request):
    """Supplies page"""
    try:
        page = Page.objects.get(page_type='supplies', is_active=True)
    except Page.DoesNotExist:
        page = None
    
    products = Product.objects.filter(
        category__category_type='supplies',
        is_active=True
    ).select_related('category')[:12]
    
    context = {
        'page': page,
        'products': products,
    }
    return render(request, 'pages/supplies.html', context)


def manpower(request):
    """Manpower services page"""
    try:
        page = Page.objects.get(page_type='manpower', is_active=True)
    except Page.DoesNotExist:
        page = None
    
    context = {'page': page}
    return render(request, 'pages/manpower.html', context)


def manpower_apply(request):
    """Manpower job application form"""
    if request.method == 'POST':
        try:
            application = ManpowerApplication.objects.create(
                full_name=request.POST.get('full_name'),
                email=request.POST.get('email'),
                phone=request.POST.get('phone'),
                date_of_birth=request.POST.get('date_of_birth'),
                address=request.POST.get('address'),
                city=request.POST.get('city'),
                position=request.POST.get('position'),
                experience_years=request.POST.get('experience_years', 0),
                education=request.POST.get('education'),
                skills=request.POST.get('skills'),
                previous_employer=request.POST.get('previous_employer', ''),
                resume=request.FILES.get('resume'),
                photo=request.FILES.get('photo'),
                id_proof=request.FILES.get('id_proof'),
            )
            
            # Send notification email to HR
            send_mail(
                subject=f'New Manpower Application - {application.position}',
                message=f'New application received from {application.full_name} for {application.position} position.',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.HR_EMAIL],
                fail_silently=True,
            )
            
            messages.success(request, 'Your application has been submitted successfully!')
            return redirect('pages:manpower')
        except Exception as e:
            messages.error(request, 'Error submitting application. Please try again.')
    
    return render(request, 'pages/manpower_apply.html')


def contact(request):
    """Contact Us page"""
    if request.method == 'POST':
        try:
            contact_message = ContactMessage.objects.create(
                name=request.POST.get('name'),
                email=request.POST.get('email'),
                phone=request.POST.get('phone', ''),
                subject=request.POST.get('subject'),
                message=request.POST.get('message'),
            )
            
            # Send notification to support
            send_mail(
                subject=f'New Contact Message - {contact_message.subject}',
                message=f'From: {contact_message.name} ({contact_message.email})\n\n{contact_message.message}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.SUPPORT_EMAIL],
                fail_silently=True,
            )
            
            messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
            return redirect('pages:contact')
        except Exception as e:
            messages.error(request, 'Error sending message. Please try again.')
    
    try:
        company_info = CompanyInfo.objects.first()
    except:
        company_info = None
    
    context = {'company_info': company_info}
    return render(request, 'pages/contact.html', context)


def company_email(request):
    """Company email access page"""
    context = {
        'email_accounts': [
            {
                'name': 'General Information',
                'email': 'info@apmc.com.np',
                'purpose': 'General inquiries, customer queries, and business information requests.',
                'icon': 'info-circle',
            },
            {
                'name': 'Administration',
                'email': 'admin@apmc.com.np',
                'purpose': 'Administrative tasks, system notifications, and internal management.',
                'icon': 'user-shield',
            },
            {
                'name': 'Customer Support',
                'email': 'support@apmc.com.np',
                'purpose': 'Customer support tickets, technical assistance, and issue resolution.',
                'icon': 'headset',
            },
            {
                'name': 'Sales Department',
                'email': 'sales@apmc.com.np',
                'purpose': 'Sales inquiries, quotations, order processing, and client communication.',
                'icon': 'chart-line',
            },
            {
                'name': 'Human Resources',
                'email': 'hr@apmc.com.np',
                'purpose': 'Job applications, recruitment, employee queries, and HR matters.',
                'icon': 'users',
            },
            {
                'name': 'Billing & Accounts',
                'email': 'billing@apmc.com.np',
                'purpose': 'Invoices, payment queries, billing issues, and financial matters.',
                'icon': 'file-invoice-dollar',
            },
        ],
        'webmail_url': 'https://mail.apmc.com.np',
        'imap_server': 'mail.apmc.com.np',
        'imap_port': 993,
        'smtp_server': 'mail.apmc.com.np',
        'smtp_port': 587,
    }
    return render(request, 'pages/company_email.html', context)


def team(request):
    """Our Team page"""
    team_members = TeamMember.objects.filter(is_active=True).order_by('order', 'name')
    
    context = {
        'team_members': team_members,
    }
    return render(request, 'pages/team.html', context)
