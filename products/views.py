from django.shortcuts import render
from django.db.models import Q
from .models import Product

def product_list(request):
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    products = Product.objects.all().order_by("-id")
    if q:
        products = products.filter(
            Q(name__icontains=q) | Q(category__icontains=q)
        )
    if cat:
        products = products.filter(category__iexact=cat)

    categories = (
        Product.objects.exclude(category="")
        .values_list("category", flat=True)
        .distinct()
        .order_by()
    )

    ctx = {"products": products, "q": q, "cat": cat, "categories": categories}
    return render(request, "products/list.html", ctx)
