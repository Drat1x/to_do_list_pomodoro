"""نقطه‌ی ورود ASGI (برای اجرای ناهمگام/async). برای این پروژه استفاده نمی‌شود ولی استاندارد است."""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")

application = get_asgi_application()
