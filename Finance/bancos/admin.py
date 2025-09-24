from django.contrib import admin
from .models import Banco
@admin.register(Banco)
class Banco(admin.ModelAdmin):
    list_display=('codigo', 'nome', 'user__username')
    list_filter=('codigo', 'nome', 'user__username')
    search_fields=('codigo', 'nome', 'user__username')
# Register your models here.
