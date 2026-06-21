"""
مسیرهای اصلی پروژه (URL Routing).

جنگو وقتی درخواستی می‌رسد، آدرس آن را با این لیست مقایسه می‌کند
و درخواست را به ویوی مناسب می‌فرستد.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # آدرس /admin/ → پنل مدیریت آماده‌ی جنگو
    path("admin/", admin.site.urls),
    # بقیه‌ی آدرس‌ها → به فایل urls اپ tasks سپرده می‌شود
    path("", include("tasks.urls")),
]
