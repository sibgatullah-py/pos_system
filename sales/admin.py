from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("invoice_number", "customer_name", "created_at")
    search_fields = ("invoice_number", "customer_name")
    inlines = [OrderItemInline]
