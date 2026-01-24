from django.shortcuts import render
from store.models import File
import logging

logger = logging.getLogger(__name__)

def home(request):
    latest = File.objects.order_by('-created_at')[:8]
    logger.info(f"Home page accessed | user={request.user if request.user.is_authenticated else 'anonymous'}")
    return render(request, "core/home.html", {"latest": latest})
