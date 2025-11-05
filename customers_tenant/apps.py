from django.apps import AppConfig


class CustomersTenantConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "customers_tenant"
    verbose_name = "Customers (Tenant)"
