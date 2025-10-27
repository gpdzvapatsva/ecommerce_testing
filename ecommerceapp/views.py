from django.shortcuts import render, redirect, get_object_or_404
from .models import Products
from .forms import ProductsForm


# Create your views here.
def index(request):
    return render(request, 'index.html')


def product_list(request):
    prod = Products.objects.all()
    context = {'prod': prod}
    return render(request, 'products.html', context)

# Adding a product
def add(request):
    if request.method == 'POST':
        form = ProductsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductsForm()

        # Optional: show existing products
    prod = Products.objects.all()
    context = {'form': form, 'prod': prod}
    return render(request, 'add_product.html', context)


# Deleting a product
def delete(request, id):
    product = get_object_or_404(Products, id=id)
    product.delete()
    return redirect('product_list')


def delete_product(request, id):
    product = get_object_or_404(Products, id=id)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'confirm_delete.html', {'product': product})

