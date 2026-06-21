"""
مدل‌ها (Models): ساختار جدول‌های دیتابیس.

هر کلاسِ مدل = یک جدول در دیتابیس.
هر ویژگی (attribute) = یک ستون از آن جدول.
"""

from django.db import models


class Task(models.Model):
    """یک «کار» (تسک) در لیست کارها."""

    # عنوان کار، یک متن کوتاه (حداکثر ۲۰۰ کاراکتر).
    title = models.CharField("عنوان کار", max_length=200)

    # آیا این کار انجام شده است؟ پیش‌فرض: خیر.
    is_done = models.BooleanField("انجام شده؟", default=False)

    # زمان ساخت کار. auto_now_add یعنی هنگام ایجاد، خودکار پر می‌شود.
    created_at = models.DateTimeField("تاریخ ساخت", auto_now_add=True)

    class Meta:
        verbose_name = "کار"
        verbose_name_plural = "کارها"
        # کارهای جدیدتر بالاتر نمایش داده می‌شوند (مرتب‌سازی نزولی بر اساس زمان).
        ordering = ["-created_at"]

    def __str__(self):
        # چیزی که در پنل ادمین و هنگام چاپ شیء نشان داده می‌شود.
        return self.title
