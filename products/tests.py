from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Product


class ProductListTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        Product.objects.create(name="Spor Ayakkabı", category="Ayakkabı", price=Decimal("1499.90"), stock_quantity=12)
        Product.objects.create(name="Bot", category="Ayakkabı", price=Decimal("2299.00"), stock_quantity=0)
        Product.objects.create(name="Çanta", category="Aksesuar", price=Decimal("899.50"), stock_quantity=4)

    def test_lists_all_products(self):
        r = self.client.get(reverse("product_list"))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.context["products"]), 3)

    def test_search_by_name(self):
        r = self.client.get(reverse("product_list"), {"q": "Çan"})
        self.assertEqual([p.name for p in r.context["products"]], ["Çanta"])

    def test_filter_by_category(self):
        r = self.client.get(reverse("product_list"), {"cat": "Ayakkabı"})
        self.assertEqual(len(r.context["products"]), 2)

    def test_out_of_stock_label(self):
        r = self.client.get(reverse("product_list"))
        self.assertContains(r, "Tükendi")
