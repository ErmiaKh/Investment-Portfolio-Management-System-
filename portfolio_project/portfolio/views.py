from django.shortcuts import render, redirect, get_object_or_404
from .models import Asset, Portfolio, Transaction  # مطمئن شوید مدل‌ها وارد شده‌اند
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db import transaction  # برای اطمینان از اتمیک بودن عملیات


@login_required
def portfolio_dashboard(request):
    # (بخش نمایش داشبورد بدون تغییر باقی می‌ماند)
    portfolio = get_object_or_404(Portfolio, user=request.user)
    total_value = 0  # محاسبه باید اینجا انجام شود

    context = {
        'portfolio': portfolio,
        'total_value': total_value,
        'assets': Asset.objects.filter(portfolio__user=request.user)  # لیست دارایی‌های کاربر
    }
    return render(request, 'portfolio/dashboard.html', context)


@login_required
def record_transaction(request):
    if request.method == 'POST':
        try:
            # دریافت داده‌ها
            asset_id = request.POST.get('asset_id')
            type_str = request.POST.get('transaction_type').upper()  # BUY, SELL
            quantity = float(request.POST.get('quantity'))
            price = float(request.POST.get('price_per_unit'))

            asset = get_object_or_404(Asset, id=asset_id)
            user_portfolio = Portfolio.objects.get(user=request.user)

            # 1. اعتبارسنجی اولیه (مثلاً اگر نوع تراکنش خرید است، آیا کاربر پول کافی دارد؟ - این بخش پیشرفته‌تر است)

            # 2. ثبت تراکنش
            transaction = Transaction.objects.create(
                portfolio=user_portfolio,
                asset=asset,
                transaction_type=type_str,
                quantity=quantity,
                price_per_unit=price,
                total_amount=quantity * price
            )

            # 3. به‌روزرسانی موجودی (Logic Core)
            if type_str == 'BUY':
                # افزایش تعداد دارایی در پورتفولیو کاربر
                user_portfolio.assets.add(asset)  # اگر مدل Portfolio یک رابطه ManyToMany با Asset دارد
                # یا: user_portfolio.quantity_held += quantity (اگر فیلد موجودی مستقیم در Portfolio باشد)

            elif type_str == 'SELL':
                # کاهش تعداد دارایی در پورتفولیو کاربر
                # این بخش نیاز به منطق پیچیده‌تری برای اطمینان از اینکه کاربر سهمی که ندارد بفروشد، دارد، دارد.
                pass  # برای سادگی فعلاً فقط ثبت می‌کنیم

            # 4. به‌روزرسانی ارزش کلی (نیاز به محاسبه مجدد در داشبورد)

            return redirect('portfolio_dashboard')

        except Exception as e:
            print(f"خطا در ثبت تراکنش: {e}")
            return JsonResponse({'error': f'خطا در پردازش تراکنش: {str(e)}'}, status=400)

    return render(request, 'portfolio/record_transaction.html')

