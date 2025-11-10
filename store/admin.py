from django.contrib import admin
from .models import FileType, File, DiscountCode

admin.site.register(FileType)
admin.site.register(File)
admin.site.register(DiscountCode)
