# core/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UsuarioApuestas

# Registramos el nuevo modelo de usuarios en el panel de Django Admin
@admin.register(UsuarioApuestas)
class UsuarioApuestasAdmin(UserAdmin):
    # Esto hace que en el panel de administración se vea el saldo y el email
    fieldsets = UserAdmin.fieldsets + (
        ('Información de Apuestas', {'fields': ('saldo',)}),
    )
    list_display = ['email', 'username', 'saldo', 'is_staff']