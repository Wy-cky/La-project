from django.contrib import admin
from .models import Group, Lab, WeeklyAssignment

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'unit')
    list_filter = ('unit',)

@admin.register(Lab)
class LabAdmin(admin.ModelAdmin):
    list_display = ('code', 'unit', 'created_by')
    list_filter = ('unit',)

@admin.register(WeeklyAssignment)
class WeeklyAssignmentAdmin(admin.ModelAdmin):
    list_display = ('unit', 'week', 'group', 'lab', 'deadline')
    list_filter = ('unit', 'week')