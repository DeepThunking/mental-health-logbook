import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mental_health_logbook.settings")

application = get_wsgi_application()
