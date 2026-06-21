"""
فرم‌ها (Forms).

به‌جای نوشتن دستی فیلدهای HTML، از ModelForm استفاده می‌کنیم؛
جنگو فرم را خودکار از روی مدل می‌سازد و اعتبارسنجی (validation) را هم انجام می‌دهد.
"""

from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    """فرم افزودن و ویرایش کار. فقط روی فیلد «عنوان» کار داریم."""

    class Meta:
        model = Task
        fields = ["title"]  # کاربر فقط عنوان را وارد می‌کند
        widgets = {
            # ظاهر input را سفارشی می‌کنیم: کلاس CSS و متن راهنما.
            "title": forms.TextInput(
                attrs={
                    "class": "task-input",
                    "placeholder": "یک کار جدید بنویس و Enter بزن...",
                    "autocomplete": "off",
                }
            )
        }
