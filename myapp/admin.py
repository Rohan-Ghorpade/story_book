from django.contrib import admin

# Register your models here.
from .models import collection, piece, book
admin.site.register(book)
admin.site.register(collection)
admin.site.register(piece)
