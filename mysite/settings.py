"""
تنظیمات پروژه‌ی جنگو.

این فایل قلبِ پیکربندی است: دیتابیس، زبان، اپلیکیشن‌ها و ...
برای سادگی فقط بخش‌های لازم را نگه داشته‌ایم.
"""

from pathlib import Path

# مسیر اصلی پروژه (پوشه‌ای که manage.py در آن است).
BASE_DIR = Path(__file__).resolve().parent.parent

# کلید امنیتی. در پروژه‌ی واقعی باید مخفی بماند؛ برای تمرین مشکلی ندارد.
SECRET_KEY = "django-insecure-demo-key-for-class-project-only"

# حالت توسعه (Debug). موقع آموزش روشن باشد تا خطاها را کامل ببینیم.
DEBUG = True

ALLOWED_HOSTS = []


# اپلیکیشن‌های نصب‌شده. اپ خودمان «tasks» در انتها اضافه شده است.
INSTALLED_APPS = [
    "django.contrib.admin",        # پنل مدیریت
    "django.contrib.auth",         # سیستم کاربر و احراز هویت
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",  # مدیریت فایل‌های ثابت (CSS/JS)
    "tasks",                       # اپلیکیشن لیست کارها (مالِ ما)
]

# میدل‌ورها: لایه‌هایی که هر درخواست از آن‌ها عبور می‌کند.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",        # محافظت در برابر حمله CSRF
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# فایل تعریف مسیرهای اصلی (URLها).
ROOT_URLCONF = "mysite.urls"

# تنظیمات قالب‌ها (Template). APP_DIRS=True یعنی جنگو پوشه‌ی
# templates داخل هر اپ را خودش پیدا می‌کند.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "mysite.wsgi.application"


# دیتابیس: از SQLite استفاده می‌کنیم؛ یک فایل ساده، بدون نیاز به نصب چیزی.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# اعتبارسنجی رمز عبور (برای پنل ادمین). در نسخه‌ی ساده خالی گذاشته‌ایم.
AUTH_PASSWORD_VALIDATORS = []


# --- تنظیمات زبان و منطقه ---
LANGUAGE_CODE = "fa"          # زبان: فارسی (پنل ادمین هم فارسی و راست‌به‌چپ می‌شود)
TIME_ZONE = "Asia/Tehran"     # منطقه‌ی زمانی: تهران
USE_I18N = True               # فعال‌سازی چندزبانگی
USE_TZ = True                 # ذخیره‌ی زمان به‌صورت استاندارد


# --- فایل‌های ثابت (CSS و JavaScript) ---
STATIC_URL = "static/"

# نوع پیش‌فرض کلید اصلی جدول‌ها.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
