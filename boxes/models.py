from django.db import models
import uuid
from PIL import Image
from io import BytesIO
from django.core.files.base import ContentFile
import os

class MysteryBox(models.Model):
    name = models.CharField(max_length=200, db_index=True)  # db_index যোগ করা হয়েছে
    slug = models.SlugField(unique=True, db_index=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, db_index=True)
    items_count = models.IntegerField(default=10)
    description = models.TextField()
    possible_items = models.JSONField(default=dict, blank=True)
    image = models.ImageField(upload_to='boxes/', blank=True, null=True)
    is_active = models.BooleanField(default=True, db_index=True)
    stock = models.IntegerField(default=0, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['is_active', 'stock']),
            models.Index(fields=['-created_at']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - ৳{self.price}"
    
    def save(self, *args, **kwargs):
        # ইমেজ অপটিমাইজেশন
        if self.image and self.image.name:
            try:
                # ইমেজ ওপেন করুন
                img = Image.open(self.image)
                
                # সাইজ কমিয়ে 800x800 করুন (অনুপাত রেখে)
                if img.height > 800 or img.width > 800:
                    img.thumbnail((800, 800), Image.Resampling.LANCZOS)
                
                # ওয়েব-অপটিমাইজড ফরম্যাটে সেভ করুন
                img_io = BytesIO()
                
                # PNG কে JPEG এ কনভার্ট করুন (ছোট সাইজ)
                if img.format == 'PNG' and img.mode == 'RGBA':
                    # RGBA কে RGB তে কনভার্ট
                    rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                    rgb_img.paste(img, mask=img.split()[3] if len(img.split()) > 3 else None)
                    rgb_img.save(img_io, format='JPEG', quality=85, optimize=True)
                else:
                    img.save(img_io, format='JPEG', quality=85, optimize=True)
                
                # ফাইল সাইজ চেক (500KB এর বেশি হলে আরও কম্প্রেস)
                if img_io.tell() > 500 * 1024:  # 500KB
                    img_io = BytesIO()
                    img.save(img_io, format='JPEG', quality=60, optimize=True)
                
                # ইমেজ সেভ করুন
                name = os.path.basename(self.image.name)
                name_without_ext = os.path.splitext(name)[0]
                new_name = f"{name_without_ext}_optimized.jpg"
                self.image.save(new_name, ContentFile(img_io.getvalue()), save=False)
                
            except Exception as e:
                print(f"Image optimization failed: {e}")
        
        super().save(*args, **kwargs)


class Order(models.Model):
    PAYMENT_CHOICES = [('bkash', 'bKash'), ('cod', 'Cash on Delivery')]
    STATUS_CHOICES = [('pending', 'Pending'), ('processing', 'Processing'), 
                      ('delivered', 'Delivered'), ('cancelled', 'Cancelled')]
    
    order_number = models.CharField(max_length=20, unique=True, editable=False, db_index=True)
    box = models.ForeignKey(MysteryBox, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, db_index=True)
    
    customer_name = models.CharField(max_length=150, db_index=True)
    customer_phone = models.CharField(max_length=20, db_index=True)
    customer_email = models.EmailField(blank=True, null=True)
    delivery_address = models.TextField()
    city = models.CharField(max_length=100, default='Dhaka', db_index=True)
    
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    payment_status = models.BooleanField(default=False, db_index=True)
    bkash_transaction_id = models.CharField(max_length=50, blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['order_number']),
        ]
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"MB-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.order_number} - {self.customer_name}"