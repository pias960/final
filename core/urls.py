from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('order/table/<int:table_id>/', views.scan_qr, name='scan_qr'),
    path('order/', views.order_page, name='order_page'),
]
