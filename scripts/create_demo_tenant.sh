#!/usr/bin/env bash
set -euo pipefail

export DJANGO_SETTINGS_MODULE=core.settings

python manage.py migrate_schemas --shared
python manage.py create_demo_tenant
python manage.py migrate_schemas --tenant

echo "Demo tenant ready at http://demo.localhost:8000"
