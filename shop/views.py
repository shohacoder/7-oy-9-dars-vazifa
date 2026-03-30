from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

from .models import Category, Product, Order, OrderProduct, ShippingAddress

def index(request):
    categories = Category.objects.all()
    products = Product.objects.all()

    context = {
        'categories' : categories,
        'products' : products   
    }
    
    return render(request, 'index.html', context)


def product_by_category(request, category_slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category)

    context = {
        'categories': categories,
        'products': products
    }

    return render(request, 'index.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    context = {
        'product': product
    }
    return render(request, 'detail.html', context)


def add_to_cart(request, product_slug, current_value):
    if request.header.get('x-requested-with') != 'XMLHttpRequest':
        return JsonResponse({'error' : 'Invalid request'}, status = 400)
    product = get_object_or_404(Product, slug = product_slug)

    order, created = Order.objects.get_or_create(user = request.user, is_complated = False)
    order_product, created = OrderProduct.objects.get_or_create(order = order, product=product)


    order_product.quantity += current_value
    order_product.price = product.price
    order_product.save()

    return JsonResponse({
        'success' : True,
        'cart_count' : current_value    
    })