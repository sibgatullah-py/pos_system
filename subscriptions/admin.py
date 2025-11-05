from django.contrib import admin
from .models import Subscription


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ("plan_name", "active_until", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("plan_name",)
