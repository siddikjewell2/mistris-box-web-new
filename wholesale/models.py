from django.db import models
from django.contrib.auth.models import User
import uuid

class Supplier(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    company_name = models.CharField(max_length=200)
    is_verified = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    country = models.CharField(max_length=100, default='Bangladesh')
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    
    def __str__(self):
        return self.company_name

class WholesaleProduct(models.Model):
    PRODUCT_UNITS = [
        ('pc', 'Piece (পিস)'),
        ('dozen', 'Dozen (ডজন)'),
        ('gross', 'Gross (গ্রস)'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    unit = models.CharField(max_length=20, choices=PRODUCT_UNITS, default='pc')
    moq = models.IntegerField(default=10)
    tiered_prices = models.JSONField(default=dict)
    stock = models.IntegerField(default=0)
    main_image = models.ImageField(upload_to='wholesale_products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    source_url = models.URLField(blank=True, null=True)  # অটো ইমপোর্টের জন্য
    
    def __str__(self):
        return self.name

class BulkOrder(models.Model):
    ORDER_STATUS = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=150)
    customer_phone = models.CharField(max_length=20)
    customer_email = models.EmailField(blank=True, null=True)
    delivery_address = models.TextField()
    city = models.CharField(max_length=100, default='Dhaka')
    items = models.JSONField()
    total_quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=50, default='cod')
    payment_status = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=ORDER_STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"WH-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.order_number