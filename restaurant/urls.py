from django.urls import path
from . import views

app_name = 'restaurant'

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('food/<int:food_id>/', views.food_detail, name='food_detail'),
    path('food/<int:food_id>/order/', views.submit_order, name='submit_order'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
