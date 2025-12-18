from django.shortcuts import render
from store.models import File

def home(request):
    latest = File.objects.order_by('-created_at')[:8]
    return render(request, "core/home.html", {"latest": latest})
