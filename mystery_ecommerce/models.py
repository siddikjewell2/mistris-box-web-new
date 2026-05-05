from django.db import models
import uuid

class MysteryBox(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    items_count = models.IntegerField(default=10)
    description = models.TextField()
    possible_items = models.JSONField(default=dict, blank=True)
    image = models.ImageField(upload_to='boxes/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - ৳{self.price}"

class Order(models.Model):
    PAYMENT_CHOICES = [('bkash', 'bKash'), ('cod', 'Cash on Delivery')]
    STATUS_CHOICES = [('pending', 'Pending'), ('processing', 'Processing'), 
                      ('delivered', 'Delivered'), ('cancelled', 'Cancelled')]
    
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    box = models.ForeignKey(MysteryBox, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    customer_name = models.CharField(max_length=150)
    customer_phone = models.CharField(max_length=20)
    customer_email = models.EmailField(blank=True, null=True)
    delivery_address = models.TextField()
    city = models.CharField(max_length=100, default='Dhaka')
    
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    payment_status = models.BooleanField(default=False)
    bkash_transaction_id = models.CharField(max_length=50, blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"MB-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.order_number} - {self.customer_name}"