from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, DiagnosticResult

class CustomUserAdmin(UserAdmin):
    # This determines which columns you see in the "Users" list table
    list_display = ('username', 'email', 'level', 'preferred_language', 'points', 'is_staff')
    
    # This adds the custom fields to the "Edit User" page
    fieldsets = UserAdmin.fieldsets + (
        ('Learning Profile', {'fields': ('preferred_language', 'level', 'points', 'is_student', 'profile_image')}),
    )
    
    # This allows you to filter users by level or language in the sidebar
    list_filter = ('level', 'preferred_language', 'is_student')

# Register the models
admin.site.register(User, CustomUserAdmin)

@admin.register(DiagnosticResult)
class DiagnosticResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'score', 'completed_at')
    list_filter = ('subject', 'completed_at')
    search_fields = ('user__username', 'subject')