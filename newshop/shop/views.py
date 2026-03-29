from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def index(request):
    categories = Category.objects.all()
    products = Product.objects.filter(is_available=True).select_related('category')
    return render(request, 'shop/index.html', {
        'categories': categories,
        'products': products,
    })


def product_by_category(request, category_slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category, is_available=True).select_related('category')
    return render(request, 'shop/index.html', {
        'categories': categories,
        'products': products,
        'active_category': category,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    related = Product.objects.filter(category=product.category, is_available=True).exclude(pk=product.pk)[:4]
    return render(request, 'shop/detail.html', {
        'product': product,
        'related': related,
    })
