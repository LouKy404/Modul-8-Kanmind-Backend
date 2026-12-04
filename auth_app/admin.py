"""Admin configuration for the custom user model."""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """Admin view for CustomUser including the fullname field."""

    list_display = ['username', 'email', 'fullname', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('KanMind', {'fields': ('fullname',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('KanMind', {'fields': ('email', 'fullname')}),
    )
