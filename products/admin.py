from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock_quantity", "created_at")
    search_fields = ("name", "category")
    list_filter = ("category",)
    ordering = ("-updated_at",)
