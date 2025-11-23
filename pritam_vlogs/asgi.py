
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pritam_vlogs.settings")

application = get_asgi_application()
