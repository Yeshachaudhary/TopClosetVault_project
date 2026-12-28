from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('consignment/', views.consignment, name='consignment'),
    path('support/', views.support, name='support'),
    path('shop/', views.shop, name='shop'),
    path('register/', views.register, name='register'),
    path('consignment/enquiry/', views.consignment_enquiry,
         name='consignment_enquiry'),
    
]