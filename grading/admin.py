from django.contrib import admin
from .models import Grade

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'score', 'graded_at', 'graded_by')
    list_filter = ('graded_at',)
    search_fields = ('student__student_id',)