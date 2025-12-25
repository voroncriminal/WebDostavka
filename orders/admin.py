from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'status', 'paid', 'created_at']
    list_filter = ['status', 'paid', 'created_at', 'payment_method']
    search_fields = ['first_name', 'last_name', 'email', 'address']
    inlines = [OrderItemInline]
    actions = ['mark_as_paid', 'mark_as_completed']

    def mark_as_paid(self, request, queryset):
        queryset.update(paid=True)

    mark_as_paid.short_description = "Пометить как оплаченные"

    def mark_as_completed(self, request, queryset):
        queryset.update(status='completed')

    mark_as_completed.short_description = "Пометить как завершенные"