from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import WholesaleProduct, Supplier, BulkOrder

def wholesale_home(request):
    """Wholesale home page - shows all active products"""
    # সব অ্যাক্টিভ পণ্য নিন (স্টক চেক না করে)
    products = WholesaleProduct.objects.filter(is_active=True)
    
    # ফিচার্ড প্রোডাক্ট (প্রথম 12টি)
    featured_products = products[:12] if products.exists() else []
    
    # সাপ্লায়ার (প্রথম 8টি)
    suppliers = Supplier.objects.filter(is_verified=True)[:8]
    
    context = {
        'featured_products': featured_products,
        'suppliers': suppliers,
        'total_products': products.count(),
        'has_products': products.exists(),
    }
    return render(request, 'wholesale/index.html', context)

def product_list(request):
    """Product list page with search and pagination"""
    products = WholesaleProduct.objects.filter(is_active=True)
    
    # সার্চ ফাংশন
    search_query = request.GET.get('q', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # পেজিনেশন (প্রতি পেজে 12টি পণ্য)
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'wholesale/product_list.html', {
        'products': page_obj, 
        'search_query': search_query,
        'total_products': products.count(),
    })

def product_detail(request, slug):
    """Product detail page"""
    product = get_object_or_404(WholesaleProduct, slug=slug, is_active=True)
    return render(request, 'wholesale/product_detail.html', {'product': product})

def suppliers(request):
    """Suppliers list page"""
    suppliers_list = Supplier.objects.filter(is_verified=True)
    return render(request, 'wholesale/suppliers.html', {'suppliers': suppliers_list})

def supplier_detail(request, supplier_id):
    """Supplier detail page with their products"""
    supplier = get_object_or_404(Supplier, id=supplier_id)
    products = WholesaleProduct.objects.filter(supplier=supplier, is_active=True)
    return render(request, 'wholesale/supplier_detail.html', {
        'supplier': supplier, 
        'products': products
    })

def wholesale_checkout(request):
    """Checkout page for wholesale orders"""
    if request.method == 'POST':
        order = BulkOrder.objects.create(
            supplier_id=request.POST.get('supplier_id', 1),
            customer_name=request.POST.get('customer_name'),
            customer_phone=request.POST.get('customer_phone'),
            customer_email=request.POST.get('customer_email', ''),
            delivery_address=request.POST.get('delivery_address'),
            city=request.POST.get('city', 'Dhaka'),
            items=request.POST.get('items', '{}'),
            total_quantity=int(request.POST.get('total_quantity', 0)),
            total_price=request.POST.get('total_price', 0),
            payment_method=request.POST.get('payment_method', 'cod'),
        )
        messages.success(request, f'Order completed! Number: {order.order_number}')
        return redirect('wholesale_order_success', order_id=order.id)
    return render(request, 'wholesale/checkout.html')

def wholesale_order_success(request, order_id):
    """Order success page"""
    order = get_object_or_404(BulkOrder, id=order_id)
    return render(request, 'wholesale/order_success.html', {'order': order})