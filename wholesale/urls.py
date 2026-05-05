from django.urls import path
from . import views

urlpatterns = [
    path('', views.wholesale_home, name='wholesale_home'),
    path('products/', views.product_list, name='wholesale_product_list'),
    path('product/<slug:slug>/', views.product_detail, name='wholesale_product_detail'),
    path('suppliers/', views.suppliers, name='wholesale_suppliers'),
    path('supplier/<int:supplier_id>/', views.supplier_detail, name='supplier_detail'),
    path('checkout/', views.wholesale_checkout, name='wholesale_checkout'),
    path('order-success/<int:order_id>/', views.wholesale_order_success, name='wholesale_order_success'),
]