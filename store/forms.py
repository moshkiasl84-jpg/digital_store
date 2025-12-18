from django import forms
from .models import File

class FileForm(forms.ModelForm):
    class Meta:
        model = File
        fields = [
            "title", "description", "keywords",
            "file_type", "price", "upload"
        ]