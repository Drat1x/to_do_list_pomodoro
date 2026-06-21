"""نقطه‌ی ورود WSGI برای اجرای پروژه روی سرور واقعی."""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")

application = get_wsgi_application()
