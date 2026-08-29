from django.contrib import admin

from .models import Product, Order, OrderItem, Wishlist


admin.site.register(Product)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer_name',
        'email',
        'city',
        'total_amount',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'customer_name',
        'email',
        'phone',
    )

    inlines = [
        OrderItemInline
    ]


admin.site.register(Wishlist)