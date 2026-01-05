from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, DiagnosticResult

class CustomUserAdmin(UserAdmin):
    model = User
    
    # 1. The List View (Columns in the table)
    # We use 'academic_level' to match your updated User model
    list_display = (
        'username', 
        'email', 
        'academic_level', 
        'preferred_language', 
        'points', 
        'is_staff'
    )
    
    # 2. The Sidebar Filters
    list_filter = ('academic_level', 'preferred_language', 'is_student')
    
    # 3. The Individual User Edit Page
    # Organized into a "Learning Profile" section for your Royal Blue dashboard data
    fieldsets = UserAdmin.fieldsets + (
        ('Learning Profile', {
            'fields': (
                'preferred_language', 
                'academic_level', 
                'points', 
                'rank', 
                'is_student', 
                'profile_image'
            )
        }),
    )

# 4. Diagnostic Results Admin
# This allows you to see how students performed in their AI assessments
@admin.register(DiagnosticResult)
class DiagnosticResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'score', 'completed_at')
    list_filter = ('subject', 'completed_at')
    search_fields = ('user__username', 'subject')

# Register the Custom User
admin.site.register(User, CustomUserAdmin)