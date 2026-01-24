from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import File, FileType
from .forms import FileForm
import logging

logger = logging.getLogger(__name__)


def file_list(request):
    file_type_id = request.GET.get("type")
    files = File.objects.all()

    if file_type_id:
        files = files.filter(file_type_id=file_type_id)

    file_types = FileType.objects.all()

    return render(request, "store/file_list.html", {
        "files": files,
        "file_types": file_types,
    })


def file_detail(request, pk):
    file = get_object_or_404(File, id=pk)
    return render(request, "store/file_detail.html", {"file": file})


@login_required
@user_passes_test(lambda u: u.is_seller)
def add_file(request):
    if request.method == "POST":
        form = FileForm(request.POST, request.FILES)
        if form.is_valid():
            file = form.save(commit=False)
            file.seller = request.user
            file.save()
            logger.info(f"File added by seller {request.user.username}")

            return redirect("file_list")
    else:
        form = FileForm()

    return render(request, "store/add_file.html", {"form": form})
