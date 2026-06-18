from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('impact/', views.impact, name='impact'),
    path('products/', views.products, name='products'),
    path('partners/', views.partners, name='partners'),
    path('pickup/', views.pickup, name='pickup'),
    
    path('FAQs/', views.FAQs, name='FAQs'),
    path('contact/', views.contact, name='contact'),

]