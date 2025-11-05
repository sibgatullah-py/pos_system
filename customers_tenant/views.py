from rest_framework import viewsets, permissions
from .models import Customer
from .serializers import CustomerSerializer


class IsAuthenticatedTenant(permissions.IsAuthenticated):
    pass


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticatedTenant]
