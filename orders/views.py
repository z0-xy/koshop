
from django.shortcuts import render, redirect
from .forms import OrderCreateForm
from .models import OrderItem
from cart.cart import Cart
from .tasks import order_created  # optional task

def order_create(request):
    cart = Cart(request)
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if cart.coupon_id:
                from coupons.models import Coupon
                try:
                    coupon = Coupon.objects.get(id=cart.coupon_id)
                    order.coupon = coupon
                    order.discount = coupon.discount
                except Coupon.DoesNotExist:
                    pass
            order.save()
            for item in cart:
                OrderItem.objects.create(order=order, product=item['product'], price=item['price'], quantity=item['quantity'])
            cart.clear()
            # try to call background task (Celery) - safe if Celery not running
            try:
                order_created.delay(order.id)
            except Exception:
                pass
            return render(request, 'orders/order/created.html', {'order': order})
    else:
        form = OrderCreateForm()
    return render(request, 'orders/order/create.html', {'cart': cart, 'form': form})
