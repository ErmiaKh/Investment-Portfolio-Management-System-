from django.db import models
from users.models import CustomUser # برای ارجاع به مدل کاربر سفارشی

class Asset(models.Model):
    """تعریف دارایی‌های قابل سرمایه‌گذاری (مثلاً بیت کوین، سهام)"""
    name = models.CharField(max_length=100, unique=True)
    ticker_symbol = models.CharField(max_length=10, unique=True) # نماد معاملاتی (BTC, AAPL)
    asset_type = models.CharField(max_length=50, choices=[
        ('CRYPTO', 'ارز دیجیتال'),
        ('STOCK', 'سهام'),
        ('BOND', 'اوراق قرضه'),
        ('CASH', 'نقد')
    ], default='CRYPTO')
    current_price = models.DecimalField(max_digits=10, decimal_places=2) # قیمت لحظه‌ای

    def __str__(self):
        return f"{self.name} ({self.ticker_symbol})"


class Portfolio(models.Model):
    """نمایش پورتفولیوی یک کاربر خاص."""
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='portfolio')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"پورتفولیوی {self.user.username}"
# portfolio/models.py (ادامه)

class Transaction(models.Model):
    """ثبت تمامی معاملات خرید و فروش."""
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='transactions')
    asset = models.ForeignKey(Asset, on_delete=models.PROTECT) # جلوگیری از حذف دارایی اگر تراکنشی روی آن ثبت شده
    transaction_type = models.CharField(max_length=10, choices=[
        ('BUY', 'خرید'),
        ('SELL', 'فروش'),
        ('DEPOSIT', 'واریز'),
        ('WITHDRAWAL', 'برداشت')
    ])
    quantity = models.DecimalField(max_digits=12, decimal_places=8) # تعداد واحد خریداری شده/فروخته شده
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=4) # قیمت واحد در زمان معامله
    transaction_date = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2) # مبلغ کل تراکنش

    def __str__(self):
        return f"{self.transaction_type} {self.quantity} از {self.asset.ticker_symbol}"
