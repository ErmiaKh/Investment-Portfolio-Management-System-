from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser  # ارجاع به مدل سفارشی ما


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # اینجا می‌توانیم منطق اضافی ثبت‌نام (مثلاً تنظیم پیش‌فرض پورتفولیو) را اضافه کنیم
            print(f"کاربر جدید با موفقیت ثبت شد: {user.username}")
            return redirect('login')  # هدایت به صفحه ورود پس از ثبت‌نام
    else:
        form = UserCreationForm()

    return render(request, 'users/register.html', {'form': form})


def home_view(request):
    # بررسی می‌کنیم که آیا کاربر وارد شده است یا خیر
    if request.user.is_authenticated:
        # اگر کاربر وارد شده، به داشبورد پرتفولیو هدایت شود (مرحله بعد)
        return redirect('portfolio_dashboard')  # ما باید این URL را در مرحله بعد بسازیم
    else:
        return render(request, 'users/home.html')  # صفحه خوش‌آمدگویی / ورود

# توجه: برای اجرای کامل، باید تنظیمات Auth را چک کنیم تا مسیر login و logout هم فعال شوند که با include('django.contrib.auth.urls') این کار را انجام می‌دهد.
