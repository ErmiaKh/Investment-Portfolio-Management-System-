from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),  # صفحه اصلی پس از ورود
    path('register/', views.register_view, name='register'), # ثبت‌نام کاربر
    # مسیرهای دیگر برای مدیریت پروفایل و غیره در آینده اضافه می‌شوند
]
