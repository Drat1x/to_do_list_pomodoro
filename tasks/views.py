"""
ویوها (Views): منطق برنامه.

هر تابع یک درخواست (request) از کاربر می‌گیرد و یک پاسخ (response) برمی‌گرداند.
این توابع همان جایی هستند که «کار اصلی» انجام می‌شود.
"""

from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def task_list(request):
    """
    صفحه‌ی اصلی: نمایش لیست کارها + فرم افزودن + تایمر پومودورو.

    - اگر درخواست از نوع GET باشد: لیست را نشان می‌دهد.
    - اگر درخواست از نوع POST باشد (یعنی فرم ارسال شده): کار جدید را ذخیره می‌کند.
    """
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():          # اعتبارسنجی: مثلاً عنوان خالی نباشد
            form.save()              # ذخیره در دیتابیس
            return redirect("task_list")  # برگشت به همان صفحه (الگوی PRG)
    else:
        form = TaskForm()            # فرم خالی برای نمایش

    # خواندن همه‌ی کارها از دیتابیس (به ترتیبی که در مدل تعیین کردیم).
    tasks = Task.objects.all()

    # شمارش‌ها برای نمایش آمار بالای صفحه.
    context = {
        "form": form,
        "tasks": tasks,
        "done_count": tasks.filter(is_done=True).count(),
        "total_count": tasks.count(),
    }
    # داده‌ها را به قالب می‌فرستیم تا HTML ساخته شود.
    return render(request, "tasks/task_list.html", context)


def toggle_task(request, pk):
    """تغییر وضعیت یک کار: انجام‌شده ⇄ انجام‌نشده."""
    task = get_object_or_404(Task, pk=pk)   # کار را پیدا کن وگرنه خطای ۴۰۴ بده
    task.is_done = not task.is_done          # وضعیت را برعکس کن
    task.save()                              # ذخیره
    return redirect("task_list")


def edit_task(request, pk):
    """ویرایش عنوان یک کار."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        # instance=task یعنی فرم روی همین کارِ موجود اعمال شود (به‌جای ساخت جدید).
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)       # فرم پرشده با مقدار فعلی
    return render(request, "tasks/task_form.html", {"form": form, "task": task})


def delete_task(request, pk):
    """حذف یک کار."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":             # حذف فقط با POST (امن‌تر است)
        task.delete()
        return redirect("task_list")
    # اگر کسی با GET آمد، یک صفحه‌ی تأیید نشان می‌دهیم.
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
