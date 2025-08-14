from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Admin configuration for the custom User model.
    """
    list_display = ('username', 'email', 'rank', 'unitname', 'designation', 'status', 'date_joined')
    list_filter = ('status', 'rank', 'unitname', 'designation', 'date_joined')
    search_fields = ('username', 'email', 'rank', 'unitname', 'designation')
    ordering = ('-date_joined',)
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Information', {
            'fields': ('rank', 'unitname', 'mobileNo', 'personalNo', 'designation', 'phoneNo', 'status')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Additional Information', {
            'fields': ('email', 'rank', 'unitname', 'mobileNo', 'personalNo', 'designation', 'phoneNo', 'status')
        }),
    )
