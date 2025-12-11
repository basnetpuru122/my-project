from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('import/', views.import_page, name='import'),
    path('export/', views.export_page, name='export'),
    path('productions/', views.productions, name='productions'),
    path('supplies/', views.supplies, name='supplies'),
    path('manpower/', views.manpower, name='manpower'),
    path('manpower/apply/', views.manpower_apply, name='manpower_apply'),
    path('contact/', views.contact, name='contact'),
    path('email/', views.company_email, name='company_email'),
    path('team/', views.team, name='team'),
]
