from datetime import date
from django.db.models import Sum, Count, F, ExpressionWrapper, DecimalField
from django.db.models.functions import TruncDate
from rest_framework import viewsets, permissions, decorators, response
from .models import Order
from .serializers import OrderSerializer


class IsAuthenticatedTenant(permissions.IsAuthenticated):
    pass


LINE_TOTAL = ExpressionWrapper(
    F("items__quantity") * F("items__unit_price"), output_field=DecimalField(max_digits=12, decimal_places=2)
)


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all().prefetch_related("items")
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticatedTenant]

    @decorators.action(detail=False, methods=["get"], url_path="reports/daily")
    def daily_report(self, request):
        today = date.today()
        total_orders = Order.objects.filter(created_at__date=today).count()
        total_amount = (
            Order.objects.filter(created_at__date=today)
            .aggregate(total=Sum(LINE_TOTAL))
            .get("total")
            or 0
        )
        return response.Response(
            {"date": str(today), "total_sales_amount": total_amount, "total_orders": total_orders}
        )

    @decorators.action(detail=False, methods=["get"], url_path="reports/monthly")
    def monthly_report(self, request):
        qs = (
            Order.objects.annotate(day=TruncDate("created_at"))
            .values("day")
            .annotate(
                total_orders=Count("id"),
                total_sales_amount=Sum(LINE_TOTAL),
            )
            .order_by("day")
        )
        data = [
            {
                "date": str(row["day"]),
                "total_sales_amount": row["total_sales_amount"] or 0,
                "total_orders": row["total_orders"],
            }
            for row in qs
        ]
        return response.Response(data)
