from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.core.mail import send_mail
from django.conf import settings
from .forms import CustomUserCreationForm
import logging

logger = logging.getLogger(__name__)

def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)

            # کاربر در ابتدا غیرفعال باشد
            user.is_active = False
            user.save()

            # ارسال ایمیل فعال‌سازی
            send_mail(
                "Active Account",
                "Please Activate Your Account.",
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
            )

            return redirect("login")
    else:
        form = CustomUserCreationForm()

    return render(request, "accounts/register.html", {"form": form})
