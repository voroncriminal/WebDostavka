from django.contrib import admin
from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'get_total_price', 'get_total_quantity', 'created_at']
    inlines = [CartItemInline]

    def get_total_price(self, obj):
        return obj.get_total_price()

    get_total_price.short_description = "Общая сумма"

    def get_total_quantity(self, obj):
        return obj.get_total_quantity()

    get_total_quantity.short_description = "Всего товаров"