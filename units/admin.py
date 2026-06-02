from django.contrib import admin
from django.shortcuts import render, redirect
from django import forms
from .models import ClassUnit
from core.utils import bulk_create_students_from_file


class ExcelUploadForm(forms.Form):
    excel_file = forms.FileField(label="Upload Student List (Excel)")


@admin.register(ClassUnit)
class ClassUnitAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'lecturer', 'academic_year', 'total_students')
    list_filter = ('academic_year',)
    search_fields = ('code', 'name')
    actions = ['bulk_upload_action']

    def total_students(self, obj):
        return obj.group_set.count() * 2 if hasattr(obj, 'group_set') else 0
    total_students.short_description = "Total Students"

    def bulk_upload_action(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Please select only ONE class unit.", level='error')
            return
        
        unit = queryset.first()
        return redirect(f'/admin/units/classunit/{unit.id}/bulk-upload/')

    bulk_upload_action.short_description = "Bulk Upload Students (Excel)"

    # Custom URL for upload
    def get_urls(self):
        from django.urls import path
        urls = super().get_urls()
        custom_urls = [
            path('<int:unit_id>/bulk-upload/', self.bulk_upload_view, name='classunit_bulk_upload'),
        ]
        return custom_urls + urls

    def bulk_upload_view(self, request, unit_id):
        unit = ClassUnit.objects.get(id=unit_id)

        if request.method == 'POST':
            form = ExcelUploadForm(request.POST, request.FILES)
            if form.is_valid():
                file = request.FILES['excel_file']
                import tempfile, os
                with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
                    for chunk in file.chunks():
                        tmp.write(chunk)
                    tmp_path = tmp.name

                try:
                    students, groups = bulk_create_students_from_file(tmp_path, unit)
                    os.unlink(tmp_path)
                    self.message_user(request, f"✅ Created {len(students)} students and {len(groups)} groups successfully!")
                except Exception as e:
                    self.message_user(request, f"❌ Error: {str(e)}", level='error')
                return redirect('admin:units_classunit_changelist')

        form = ExcelUploadForm()
        return render(request, 'admin/bulk_upload.html', {'form': form, 'unit': unit})
    