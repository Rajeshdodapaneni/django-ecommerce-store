from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from shop.models import Product
from .models import Cart, CartItem

# Create your views here.
@login_required
def add_to_cart(request, product_id):
    product=get_object_or_404(Product,id=product_id)
    cart,created=Cart.objects.get_or_create(user=request.user)

    cart_item, item_created=CartItem.objects.get_or_create(cart=cart,product=product)

    if not item_created:
        cart_item.quantity+=1
        cart_item.save()
    return redirect('view_cart')





@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'cart.html', {'cart': cart})

@login_required
def remove_item(request,item_id):
    cart=Cart.objects.get(user=request.user)
    item=get_object_or_404(CartItem,id=item_id, cart=cart)
    item.delete()
    return redirect('view_cart')