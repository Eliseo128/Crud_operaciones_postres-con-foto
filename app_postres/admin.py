from django.contrib import admin
from .models import Postres

@admin.register(Postres)
class PostresAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'existencia', 'created_at')
    search_fields = ('nombre',)
    list_filter = ('created_at',)