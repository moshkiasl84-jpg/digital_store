from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    is_seller = models.BooleanField(default=False, verbose_name="فروشنده است؟")

    def __str__(self):
        return self.username

