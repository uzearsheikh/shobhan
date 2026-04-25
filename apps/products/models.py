from django.db import models
from apps.accounts.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    story = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    price_inr = models.DecimalField(max_digits=10, decimal_places=2)
    price_credits = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products/')
    image2 = models.ImageField(upload_to='products/', blank=True, null=True)
    creator = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class OldClothDonation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('received', 'Received'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    description = models.TextField()
    image = models.ImageField(upload_to='donations/', blank=True, null=True)
    condition = models.CharField(max_length=50, choices=[
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
    ], default='good')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    credits_assigned = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    admin_note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.condition} - {self.status}"
