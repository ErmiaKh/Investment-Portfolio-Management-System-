from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    """مدل سفارشی کاربر برای سیستم مالی."""
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    account_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    # *** تغییرات کلیدی در اینجا اعمال می‌شود ***
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name=('groups'),
        blank=True,
        related_name="custom_user_set",  # <-- اضافه کردن related_name برای گروه‌ها
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name=('user permissions'),
        blank=True,
        related_name="custom_user_set", # <-- اضافه کردن related_name برای مجوزها
    )

    def __str__(self):
        return self.username

