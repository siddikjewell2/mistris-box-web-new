from django.contrib import admin
from django.http import HttpResponse
from django.urls import path
from django.utils.html import format_html
from .models import MysteryBox, Order

def print_order_html(order):
    return f"""
    <!DOCTYPE html>
    <html>
    <head><meta charset="UTF-8"><title>Order {order.order_number}</title>
    <style>
        body {{ font-family: Arial, sans-serif; padding: 20px; }}
        .card {{ max-width: 400px; margin: auto; border: 2px solid #000; padding: 20px; border-radius: 10px; }}
        .header {{ text-align: center; border-bottom: 2px solid #e74c3c; }}
        h1 {{ color: #e74c3c; }}
        .print-btn {{ background: #e74c3c; color: white; padding: 10px 20px; border: none; cursor: pointer; }}
        @media print {{ .print-btn {{ display: none; }} }}
    </style>
    </head>
    <body>
        <div class="card">
            <div class="header"><h1>🎁 Mystery Box</h1><p>Delivery Address</p></div>
            <p><strong>Order:</strong> {order.order_number}</p>
            <p><strong>Date:</strong> {order.created_at.strftime('%d/%m/%Y')}</p>
            <p><strong>Name:</strong> {order.customer_name}</p>
            <p><strong>Phone:</strong> {order.customer_phone}</p>
            <p><strong>Address:</strong> {order.delivery_address}</p>
            <p><strong>City:</strong> {order.city}</p>
            <p><strong>Product:</strong> {order.box.name if order.box else 'N/A'} x {order.quantity}</p>
            <p><strong>Total:</strong> ৳{order.total_price}</p>
            <button onclick="window.print()" class="print-btn">🖨️ Print</button>
        </div>
    </body>
    </html>
    """

@admin.register(MysteryBox)
class MysteryBoxAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock', 'is_active']
    list_editable = ['price', 'stock', 'is_active']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer_name', 'customer_phone', 'total_price', 'status', 'print_btn']
    list_editable = ['status']
    search_fields = ['order_number', 'customer_name']
    list_filter = ['status', 'payment_method']
    
    def print_btn(self, obj):
        return format_html('<a href="print/{}/" target="_blank" style="background:#e74c3c;color:white;padding:5px 10px;text-decoration:none;border-radius:5px;">🖨️ Print</a>', obj.id)
    print_btn.short_description = 'Print'
    
    def get_urls(self):
        urls = super().get_urls()
        return [path('print/<int:order_id>/', self.print_view)] + urls
    
    def print_view(self, request, order_id):
        order = Order.objects.get(id=order_id)
        return HttpResponse(print_order_html(order))