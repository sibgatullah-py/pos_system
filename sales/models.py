from django.db import models
from django.utils import timezone
from django.db.models import Sum, F

from products.models import Product


class Order(models.Model):
    invoice_number = models.CharField(max_length=20, unique=True, editable=False)
    customer_name = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.invoice_number

    def save(self, *args, **kwargs):
        if not self.invoice_number:
            today_str = timezone.now().strftime("%Y%m%d")
            prefix = f"INV{today_str}"
            last = (
                Order.objects.filter(invoice_number__startswith=prefix)
                .order_by("invoice_number")
                .last()
            )
            last_seq = 0
            if last:
                try:
                    last_seq = int(last.invoice_number[-4:])
                except Exception:
                    last_seq = 0
            self.invoice_number = f"{prefix}{last_seq + 1:04d}"
        super().save(*args, **kwargs)

    @property
    def total_amount(self):
        return (
            self.items.aggregate(total=Sum(F("quantity") * F("unit_price")))
            .get("total")
            or 0
        )


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name="order_items", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self) -> str:
        return f"{self.product} x {self.quantity}"
