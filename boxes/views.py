from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers, vary_on_cookie
from django.db.models import Q
from .models import MysteryBox, Order
from .forms import OrderForm
import time

# ============= ক্যাশে ডেকোরেটর (15 মিনিট) =============
@cache_page(60 * 15)  # 15 মিনিট ক্যাশে থাকবে
@vary_on_headers('User-Agent')
def home(request):
    """Home page with pagination and optimization"""
    # কুয়েরি অপটিমাইজেশন - select_related ব্যবহার করুন
    boxes = MysteryBox.objects.filter(is_active=True, stock__gt=0).select_related()
    
    # পেজিনেশন (প্রতি পেজে 9টি বক্স)
    paginator = Paginator(boxes, 9)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    # কুয়েরি কাউন্ট কমাতে
    boxes_count = boxes.count()
    
    context = {
        'boxes': page_obj,
        'page_obj': page_obj,
        'boxes_count': boxes_count,
    }
    return render(request, 'boxes/home.html', context)


def box_detail(request, slug):
    """Product detail page with caching"""
    # Cache key based on slug
    from django.core.cache import cache
    cache_key = f'box_detail_{slug}'
    box = cache.get(cache_key)
    
    if not box:
        box = get_object_or_404(MysteryBox, slug=slug, is_active=True)
        cache.set(cache_key, box, 60 * 30)  # 30 মিনিট ক্যাশে
    
    return render(request, 'boxes/box_detail.html', {'box': box})


def checkout(request, slug):
    """Checkout page"""
    box = get_object_or_404(MysteryBox, slug=slug)
    
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            # অর্ডার তৈরি
            order = Order.objects.create(
                box=box,
                quantity=form.cleaned_data['quantity'],
                total_price=box.price * form.cleaned_data['quantity'],
                customer_name=form.cleaned_data['customer_name'],
                customer_phone=form.cleaned_data['customer_phone'],
                customer_email=form.cleaned_data.get('customer_email', ''),
                delivery_address=form.cleaned_data['delivery_address'],
                city=form.cleaned_data.get('city', 'Dhaka'),
                payment_method=form.cleaned_data['payment_method'],
                notes=form.cleaned_data.get('notes', ''),
            )
            
            # ক্যাশে ক্লিয়ার করুন (হোম পেজ রিফ্রেশ করতে)
            from django.core.cache import cache
            cache.delete('home_page_cache')
            
            if order.payment_method == 'bkash':
                return redirect('bkash_payment', order_id=order.id)
            else:
                box.stock -= order.quantity
                box.save()
                messages.success(request, f'Order Number: {order.order_number}')
                return redirect('order_success', order_id=order.id)
    else:
        form = OrderForm(initial={'quantity': 1})
    
    return render(request, 'boxes/checkout.html', {'box': box, 'form': form})


def bkash_payment(request, order_id):
    """bKash payment page"""
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        transaction_id = request.POST.get('transaction_id')
        if transaction_id:
            order.bkash_transaction_id = transaction_id
            order.payment_status = True
            order.status = 'processing'
            order.save()
            order.box.stock -= order.quantity
            order.box.save()
            messages.success(request, f'Payment Success! Order: {order.order_number}')
            return redirect('order_success', order_id=order.id)
        else:
            messages.error(request, 'Please enter valid transaction ID')
    
    return render(request, 'boxes/bkash_payment.html', {'order': order})


def order_success(request, order_id):
    """Order success page"""
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'boxes/order_success.html', {'order': order})