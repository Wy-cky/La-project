from django.db import models
from core.models import User

class ClassUnit(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    lecturer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                                limit_choices_to={'is_lecturer': True})
    academic_year = models.CharField(max_length=20)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_units')

    def __str__(self):
        return f"{self.code} - {self.name}"