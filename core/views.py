
from django.shortcuts import render
from .product_data import PRODUCTS


def home(request):
    return render(request, 'core/home.html', {
        'featured_products': PRODUCTS[:3],
    })


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    return render(request, 'core/contact.html')


def consignment(request):
    return render(request, 'core/consignment.html')


def support(request):
    return render(request, 'core/support.html')


def shop(request):
    products = PRODUCTS.copy()

    category = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()

    if category:
        products = [
            product for product in products
            if product['category'] == category
        ]

    if query:
        products = [
            product for product in products
            if query.lower() in product['name'].lower()
            or query.lower() in product['category'].lower()
        ]

    return render(request, 'core/shop.html', {
        'products': products,
        'selected_category': category,
        'query': query,
    })


def register(request):
    return render(request, 'core/register.html')


def consignment_enquiry(request):
    return render(request, 'core/consignment_enquiry.html')
