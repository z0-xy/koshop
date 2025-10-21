
from celery import shared_task
from django.core.mail import send_mail
from .models import Order

@shared_task
def order_created(order_id):
    order = Order.objects.get(id=order_id)
    subject = f'Order nr. {order_id}'
    message = f'Dear {order.first_name},\\n\\nYou have successfully placed an order. Your order id is {order.id}.'
    send_mail(subject, message, 'admin@koreashop.local', [order.email])
    return True
