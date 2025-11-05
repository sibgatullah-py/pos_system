# core/urls.py
from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse
from django.conf import settings
from django.conf.urls.static import static

def home(_request):
    return HttpResponse("POS System API is running")

urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),

    # Auth endpoints
    path("api/auth/", include("dj_rest_auth.urls")),
    path("api/auth/registration/", include("dj_rest_auth.registration.urls")),

    # Tenant-specific apps
    path("api/", include("products.urls")),
    path("api/", include("sales.urls")),
    path("api/", include("customers_tenant.urls")),
    path("api/", include("subscriptions.urls")),
]

# Serve static files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
