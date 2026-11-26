"""WSGI config for the E-Homes project."""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ehome_project.settings')

application = get_wsgi_application()
