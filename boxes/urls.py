from django.urls import path
from django.views.decorators.cache import cache_page
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('box/<slug:slug>/', views.box_detail, name='box_detail'),
    path('checkout/<slug:slug>/', views.checkout, name='checkout'),
    path('bkash-payment/<int:order_id>/', views.bkash_payment, name='bkash_payment'),
    path('order-success/<int:order_id>/', views.order_success, name='order_success'),
]