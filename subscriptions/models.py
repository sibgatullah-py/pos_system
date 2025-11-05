from django.db import models


class Subscription(models.Model):
    plan_name = models.CharField(max_length=100)
    active_until = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.plan_name} ({'active' if self.is_active else 'inactive'})"
