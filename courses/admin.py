from django.contrib import admin
from .models import Subject, Lesson

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 3 # Gives you 3 empty rows to start with

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'level')
    list_filter = ('level',)
    inlines = [LessonInline]
    search_fields = ('name',)

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'order', 'xp_reward')
    list_editable = ('order', 'xp_reward') # Change values directly in the list
    search_fields = ('title',)

# Register your models here.
