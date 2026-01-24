from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Purchase
from store.models import File
import logging


logger = logging.getLogger(__name__)


@login_required
def buy_file(request, file_id):
    file = get_object_or_404(File, id=file_id)

    Purchase.objects.create(
        buyer=request.user,
        file=file,
        final_price=file.price
    )

    logger.info(
        f"User {request.user.username} bought file {file.id} for {file.price}"
    )

    return redirect("my_orders")


@login_required
def my_orders(request):
    purchases = Purchase.objects.filter(buyer=request.user)
    return render(request, "orders/my_orders.html", {"purchases": purchases})
