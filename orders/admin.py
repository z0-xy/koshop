from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'address', 'postal_code', 'city', 'paid', 'created']
    list_filter = ['paid', 'created', 'updated']
    inlines = [OrderItemInline]

    actions = ['mark_as_paid']

    @admin.action(description='Отметить как оплаченные')
    def mark_as_paid(self, request, queryset):
        updated_count = queryset.update(paid=True)
        self.message_user(request, f'{updated_count} заказ(ов) отмечено как оплаченные.')

