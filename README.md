# POS SaaS Backend

A multi-tenant Point of Sale (POS) Software as a Service (SaaS) backend built with Django REST Framework.

## Features

- **Multi-tenancy**: Separate data isolation for each client using django-tenants
- **Authentication**: JWT-based authentication with social login (Google)
- **Product Management**: CRUD operations for products
- **Sales Management**: Transaction handling and sales tracking
- **Customer Management**: Both tenant-level and customer-specific data
- **Subscription Management**: Handle SaaS subscriptions
- **REST API**: Full REST API with OpenAPI documentation

## Tech Stack

- **Backend**: Django 4.x + Django REST Framework
- **Database**: PostgreSQL (Neon) / SQLite (development)
- **Authentication**: dj-rest-auth + allauth
- **Multi-tenancy**: django-tenants
- **API Documentation**: drf-spectacular
- **Environment**: python-dotenv

## Project Structure

```
pos_saas_backend/
├── accounts/           # User authentication & profiles
├── core/              # Django project settings
├── customers/         # Tenant management (shared)
├── customers_tenant/  # Customer data (tenant-specific)
├── products/          # Product management (tenant-specific)
├── sales/             # Sales transactions (tenant-specific)
├── subscriptions/     # Subscription management (tenant-specific)
├── tests/             # Project-level tests
├── static/            # Static files
├── staticfiles/       # Collected static files
└── scripts/           # Utility scripts
```

## Setup

### Prerequisites

- Python 3.8+
- PostgreSQL (for production)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd pos_saas_backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment setup**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Database setup**
   ```bash
   python manage.py migrate_schemas --shared
   python manage.py collectstatic --noinput
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

### Database configuration (Neon Postgres)

1. Create a `.env` file in the project root based on `.env.example` and set `NEON_DATABASE_URL`:

   ```env
   NEON_DATABASE_URL=postgresql://user:password@host:port/dbname
   DJANGO_SECRET_KEY=yourkey
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

2. Note: `django-tenants` requires PostgreSQL. Running with SQLite will not work with the tenant middleware. In production (`DJANGO_DEBUG=False`), the app will error if `NEON_DATABASE_URL` is missing.

3. After configuring, you should see the startup log: `Connected to Neon Postgres`.

## Environment Variables

Create a `.env` file in the project root:

```env
# Django
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
NEON_DATABASE_URL=postgresql://user:password@host:port/database

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# Google OAuth (optional)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Email
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Site
SITE_DOMAIN=localhost
```

## API Documentation

- **Swagger UI**: `http://localhost:8000/api/schema/swagger-ui/`
- **ReDoc**: `http://localhost:8000/api/schema/redoc/`
- **OpenAPI Schema**: `http://localhost:8000/api/schema/`

## Multi-Tenancy

This project uses schema-based multi-tenancy:

- **Shared Apps**: Authentication, tenant management
- **Tenant Apps**: Products, sales, customers, subscriptions
- Each tenant gets isolated database schemas

### Creating a Tenant

```bash
python manage.py shell
```

```python
from customers.models import Client, Domain

# Create tenant
tenant = Client(schema_name='demo', name='Demo Company')
tenant.save()

# Add domain
domain = Domain(domain='demo.localhost', tenant=tenant, is_primary=True)
domain.save()
```

## API Endpoints

### Authentication
- `POST /api/auth/login/` - Login
- `POST /api/auth/logout/` - Logout
- `POST /api/auth/registration/` - Register

### Products (Tenant-specific)
- `GET /api/products/` - List products
- `POST /api/products/` - Create product
- `GET /api/products/{id}/` - Get product
- `PUT /api/products/{id}/` - Update product
- `DELETE /api/products/{id}/` - Delete product

### Sales (Tenant-specific)
- `GET /api/sales/` - List sales
- `POST /api/sales/` - Create sale
- `GET /api/sales/{id}/` - Get sale

### Customers (Tenant-specific)
- `GET /api/customers/` - List customers
- `POST /api/customers/` - Create customer

### Subscriptions (Tenant-specific)
- `GET /api/subscriptions/` - List subscriptions
- `POST /api/subscriptions/` - Create subscription

## Testing

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test products

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

## Deployment

### Production Settings

1. Set `DJANGO_DEBUG=False`
2. Configure PostgreSQL database
3. Set proper `ALLOWED_HOSTS`
4. Configure email backend
5. Set up static file serving
6. Use environment variables for secrets

### Database Migration

```bash
# Migrate shared schemas
python manage.py migrate_schemas --shared

# Migrate all tenant schemas
python manage.py migrate_schemas --tenant
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.