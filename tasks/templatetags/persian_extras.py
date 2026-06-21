"""
تگ‌ها و فیلترهای سفارشی قالب.

با این کار می‌توانیم در قالب‌های HTML از فیلتر خودمان استفاده کنیم؛
مثلاً {{ 123|persian_digits }} خروجی «۱۲۳» می‌دهد.
"""

from django import template

# هر فایل تگ سفارشی باید یک شیء register داشته باشد.
register = template.Library()

# جدول تبدیل رقم‌های انگلیسی به فارسی.
ENGLISH_TO_PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


@register.filter
def persian_digits(value):
    """رقم‌های انگلیسی داخل متن را به فارسی تبدیل می‌کند."""
    return str(value).translate(ENGLISH_TO_PERSIAN)
