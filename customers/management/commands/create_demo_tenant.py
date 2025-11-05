from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import connection

from customers.models import Client, Domain


class Command(BaseCommand):
    help = "Create a demo tenant with schema 'demo' and domain 'demo.localhost'"

    def handle(self, *args, **options):
        User = get_user_model()

        # Ensure a superuser on public schema
        if not User.objects.filter(is_superuser=True).exists():
            self.stdout.write("Creating public superuser: admin@example.com / admin1234")
            User.objects.create_superuser(
                email="admin@example.com",
                password="admin1234",
                username="admin",
            )

        if Client.objects.filter(schema_name="demo").exists():
            client = Client.objects.get(schema_name="demo")
            self.stdout.write(self.style.WARNING("Demo tenant already exists."))
        else:
            client = Client(schema_name="demo", name="Demo Tenant", on_trial=True)
            client.save()  # auto_create_schema=True will create the schema
            self.stdout.write(self.style.SUCCESS("Created demo tenant schema 'demo'"))

        if not Domain.objects.filter(domain="demo.localhost").exists():
            Domain.objects.create(domain="demo.localhost", tenant=client, is_primary=True)
            self.stdout.write(self.style.SUCCESS("Created domain demo.localhost"))
        else:
            self.stdout.write(self.style.WARNING("Domain demo.localhost already exists."))

        # Create a demo admin user inside tenant schema
        with connection.cursor() as cursor:
            cursor.execute('SET search_path to "%s"', [client.schema_name])
        tenant_user = get_user_model()
        if not tenant_user.objects.filter(email="owner@demo.local").exists():
            tenant_user.objects.create_superuser(
                email="owner@demo.local", password="admin1234", username="owner"
            )
            self.stdout.write(self.style.SUCCESS("Created tenant admin owner@demo.local / admin1234"))
        else:
            self.stdout.write(self.style.WARNING("Tenant admin already exists."))

        self.stdout.write(self.style.SUCCESS("Demo tenant setup complete."))
