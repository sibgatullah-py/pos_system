from django.contrib.auth import get_user_model
from django.test import override_settings
from django.urls import reverse
from rest_framework.test import APIClient
from django_tenants.test.cases import TenantTestCase
from customers.models import Client, Domain
from products.models import Category, Product


class ProductModelTest(TenantTestCase):
    @classmethod
    def setup_tenant(cls, tenant):
        tenant.name = "Test Tenant"

    def setUp(self):
        # auth user
        self.user = get_user_model().objects.create_user(
            email="user@tenant.local", password="testpass123", username="user"
        )
        self.client_api = APIClient()
        self.client_api.force_authenticate(self.user)

    def test_create_product(self):
        cat = Category.objects.create(name="Beverages")
        product = Product.objects.create(
            name="Cola",
            sku="SKU-001",
            barcode="1234567890",
            category=cat,
            unit_price=1.5,
            cost_price=1.0,
            stock=10,
        )
        self.assertEqual(product.sku, "SKU-001")
        self.assertTrue(product.is_active)
