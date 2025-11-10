from django.db import models
from django.conf import settings

# از نام اپ و مدل به صورت رشته استفاده می‌کنیم تا از ارورهای circular import جلوگیری شود
class Purchase(models.Model):
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="خریدار")
    file = models.ForeignKey('store.File', on_delete=models.CASCADE, verbose_name="فایل خریداری‌شده")
    discount = models.ForeignKey('store.DiscountCode', on_delete=models.SET_NULL, null=True, blank=True)
    final_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت نهایی")
    purchase_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ خرید")

    def __str__(self):
        return f"{self.buyer.username} - {self.file.title}"