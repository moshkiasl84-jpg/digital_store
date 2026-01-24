from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_seller = models.BooleanField(default=False, verbose_name="فروشنده است؟")
    is_buyer = models.BooleanField(default=True, verbose_name="خریدار است؟")
    is_email_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username