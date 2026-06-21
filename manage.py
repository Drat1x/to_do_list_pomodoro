#!/usr/bin/env python
"""ابزار خط فرمان جنگو برای اجرای دستورات مدیریتی (runserver، migrate، ...)."""
import os
import sys


def main():
    # به جنگو می‌گوییم فایل تنظیمات کجاست.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "جنگو پیدا نشد. آیا آن را نصب کرده‌اید؟ "
            "(دستور: pip install django)"
        ) from exc
    # دستوری که در ترمینال نوشته‌ایم را اجرا می‌کند.
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
