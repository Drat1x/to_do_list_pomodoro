"""
مسیرهای اپلیکیشن tasks.

هر آدرس را به یک ویو (تابع) وصل می‌کنیم.
نام (name) هر مسیر در قالب‌ها با {% url 'name' %} استفاده می‌شود.
"""

from django.urls import path

from . import views

urlpatterns = [
    # صفحه‌ی اصلی → نمایش لیست و افزودن کار
    path("", views.task_list, name="task_list"),
    # تغییر وضعیت انجام‌شدن یک کار (pk = شناسه‌ی کار در دیتابیس)
    path("toggle/<int:pk>/", views.toggle_task, name="toggle_task"),
    # ویرایش یک کار
    path("edit/<int:pk>/", views.edit_task, name="edit_task"),
    # حذف یک کار
    path("delete/<int:pk>/", views.delete_task, name="delete_task"),
]
