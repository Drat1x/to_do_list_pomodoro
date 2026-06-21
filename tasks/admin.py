"""
پنل ادمین.

با ثبت مدل Task اینجا، می‌توانیم کارها را از طریق پنل آماده‌ی جنگو
(آدرس /admin/) هم مدیریت کنیم.
"""

from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # ستون‌هایی که در لیست ادمین نشان داده می‌شوند.
    list_display = ("title", "is_done", "created_at")
    # فیلتر کنار صفحه بر اساس وضعیت انجام.
    list_filter = ("is_done",)
    # جعبه‌ی جست‌وجو روی عنوان.
    search_fields = ("title",)
