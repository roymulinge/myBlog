from django.contrib import admin

from myapp.models import Author, Blog

# Register your models here.
admin.site.register(Author)
admin.site.register(Blog)