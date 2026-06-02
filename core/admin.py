from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, StudentProfile

class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'is_admin', 'is_lecturer', 'is_staff')
    list_filter = ('is_admin', 'is_lecturer', 'is_staff')
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('is_admin', 'is_lecturer')}),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Custom Fields', {'fields': ('is_admin', 'is_lecturer')}),
    )

admin.site.register(User, UserAdmin)

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'user')
    search_fields = ('student_id', 'user__username')