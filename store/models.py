from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.conf import settings

class FileType(models.Model):
    name = models.CharField(max_length=50, verbose_name="نوع فایل")

    def __str__(self):
        return self.name


class File(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان فایل")
    description = models.TextField(verbose_name="توضیحات")
    keywords = models.CharField(max_length=200, blank=True, verbose_name="کلمات کلیدی")
    file_type = models.ForeignKey(FileType, on_delete=models.CASCADE, verbose_name="نوع فایل")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت (تومان)")
    upload = models.FileField(upload_to='uploads/', verbose_name="فایل")
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="فروشنده")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class DiscountCode(models.Model):
    code = models.CharField(max_length=20, unique=True, verbose_name="کد تخفیف")
    percent = models.PositiveIntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], verbose_name="درصد تخفیف")
    expire_date = models.DateField(verbose_name="تاریخ انقضا")

    def __str__(self):
        return self.code
