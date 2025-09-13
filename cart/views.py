from django.shortcuts import render , get_object_or_404
from .cart import Cart
from shop.models import Product
from django.http import JsonResponse

# Create your views here.

def cart_add(request):
    cart=Cart(request)
    if request.POST.get('action')=='post':# در اینجا میخواهیم مطمئن بشیم که اون چیزی که به این ویو ارسال شده از دکمه بوده
        product_id=int(request.POST.get('product_id'))
        product=get_object_or_404(Product,id=product_id)
        cart.add(product=product)
        cart_quantity=cart.__len__()
        #response=JsonResponse({'Product name':product.name})
        response=JsonResponse({'qty':cart_quantity})
        return response
def cart_summary(request):
    cart = Cart(request)
    return render(request, 'cart_summary.html', {'cart': cart})
def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        cart.remove(product_id)
        cart_quantity = cart.__len__()
        response = JsonResponse({'qty': cart_quantity})
        return response
def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        qty = int(request.POST.get('qty'))
        cart.update(product_id=product_id, qty=qty)
        cart_quantity = cart.__len__()
        response = JsonResponse({'qty': cart_quantity})
        return response

