from django.db import models
from django.utils import timezone

class Product(models.Model):
    name = models.CharField(max_length=120)
    category = models.CharField(max_length=60, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)  # kritik!
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
