from django.contrib import admin, messages
from django.shortcuts import redirect, render
from django.urls import path
from django.http import HttpResponseRedirect
from django.utils.html import format_html
from django.core.files.base import ContentFile
from django.utils.text import slugify

from .models import Supplier, WholesaleProduct, BulkOrder
from .utils.scraper import scrape_product_data


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'country', 'is_verified', 'rating']
    list_editable = ['is_verified', 'rating']
    search_fields = ['company_name']


@admin.register(WholesaleProduct)
class WholesaleProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'supplier', 'unit', 'moq', 'is_active', 'source_url_link']
    list_editable = ['is_active']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
    
    def source_url_link(self, obj):
        if obj.source_url:
            return format_html('<a href="{}" target="_blank">🔗 Source Link</a>', obj.source_url)
        return '-'
    source_url_link.short_description = 'Source URL'
    
    def get_urls(self):
        urls = super().get_urls()
        my_urls = [
            path('scrape-and-add/', self.scrape_and_add_view, name='scrape_and_add'),
        ]
        return my_urls + urls
    
    def scrape_and_add_view(self, request):
        """URL থেকে পণ্য স্ক্র্যাপ করে যোগ করার ভিউ"""
        if request.method == 'POST':
            url = request.POST.get('product_url')
            if url:
                # 1. ডাটা স্ক্র্যাপ করুন
                data = scrape_product_data(url)
                
                if data.get('success'):
                    # 2. সাপ্লায়ার তৈরি বা পাওয়া
                    supplier, _ = Supplier.objects.get_or_create(
                        company_name="Auto Imported Supplier",
                        defaults={
                            'city': 'Dhaka', 
                            'phone': '01700000000', 
                            'is_verified': True,
                            'country': 'Bangladesh'
                        }
                    )
                    
                    # 3. স্লাগ তৈরি করুন
                    base_slug = slugify(data['name'])
                    slug = base_slug
                    counter = 1
                    while WholesaleProduct.objects.filter(slug=slug).exists():
                        slug = f"{base_slug}-{counter}"
                        counter += 1
                    
                    # 4. টায়ার্ড প্রাইস তৈরি করুন
                    price = float(data['price'])
                    tiered_prices = {
                        "1-99": price,
                        "100-499": round(price * 0.95, 2),
                        "500+": round(price * 0.90, 2)
                    }
                    
                    # 5. পণ্য তৈরি করুন
                    product = WholesaleProduct.objects.create(
                        name=data['name'][:200],
                        slug=slug,
                        supplier=supplier,
                        description=data['description'],
                        short_description=data['description'][:300] if data['description'] else 'No description available',
                        unit='pc',
                        moq=10,
                        tiered_prices=tiered_prices,
                        stock=100,
                        is_active=True,
                        source_url=url
                    )
                    
                    # 6. ছবি ডাউনলোড ও সেট করুন
                    if data.get('image_content'):
                        try:
                            file_name = f"{slug}.jpg"
                            product.main_image.save(file_name, ContentFile(data['image_content']), save=True)
                            self.message_user(request, f'✅ Product "{product.name}" added successfully with image!', messages.SUCCESS)
                        except Exception as e:
                            self.message_user(request, f'⚠️ Product "{product.name}" added but image download failed: {e}', messages.WARNING)
                    else:
                        self.message_user(request, f'✅ Product "{product.name}" added successfully (no image found)', messages.SUCCESS)
                else:
                    self.message_user(request, f'❌ Failed to scrape product from URL. Error: {data.get("error", "Unknown error")}', messages.ERROR)
            else:
                self.message_user(request, '❌ Please enter a valid URL', messages.ERROR)
            
            return HttpResponseRedirect("../")
        
        # GET request এর জন্য ফর্ম দেখান
        return render(request, 'admin/wholesale/wholesaleproduct/scrape_form.html')
    
    # একশন - একাধিক পণ্য রি-স্ক্র্যাপ করার জন্য
    actions = ['re_scrape_selected_products']
    
    def re_scrape_selected_products(self, request, queryset):
        """সিলেক্ট করা পণ্যগুলো পুনরায় স্ক্র্যাপ করুন"""
        updated_count = 0
        failed_count = 0
        
        for product in queryset:
            if product.source_url:
                data = scrape_product_data(product.source_url)
                if data.get('success'):
                    # পণ্যের তথ্য আপডেট করুন
                    product.name = data['name'][:200]
                    product.description = data['description']
                    product.short_description = data['description'][:300] if data['description'] else 'No description'
                    
                    # দাম আপডেট করুন
                    price = float(data['price'])
                    product.tiered_prices = {
                        "1-99": price,
                        "100-499": round(price * 0.95, 2),
                        "500+": round(price * 0.90, 2)
                    }
                    
                    # ছবি আপডেট করুন
                    if data.get('image_content'):
                        try:
                            file_name = f"{product.slug}.jpg"
                            product.main_image.save(file_name, ContentFile(data['image_content']), save=False)
                        except:
                            pass
                    
                    product.save()
                    updated_count += 1
                else:
                    failed_count += 1
        
        self.message_user(request, f'✅ Updated: {updated_count} products, ❌ Failed: {failed_count}', messages.SUCCESS)
    re_scrape_selected_products.short_description = "Re-scrape selected products from source URL"


@admin.register(BulkOrder)
class BulkOrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer_name', 'customer_phone', 'total_price', 'status', 'created_at']
    list_editable = ['status']
    search_fields = ['order_number', 'customer_name', 'customer_phone']
    list_filter = ['status', 'created_at']
    readonly_fields = ['order_number', 'created_at']
    
    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'supplier', 'items', 'total_quantity', 'total_price')
        }),
        ('Customer Information', {
            'fields': ('customer_name', 'customer_phone', 'customer_email', 'delivery_address', 'city')
        }),
        ('Payment & Status', {
            'fields': ('payment_method', 'payment_status', 'status', 'created_at')
        }),
    )