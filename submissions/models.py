from django.db import models
from labs.models import WeeklyAssignment
from core.models import StudentProfile

class Submission(models.Model):
    assignment = models.ForeignKey(WeeklyAssignment, on_delete=models.CASCADE)
    file = models.FileField(upload_to='submissions/%Y/%m/%d/')
    submitted_at = models.DateTimeField(auto_now_add=True)
    signed_by = models.ManyToManyField(StudentProfile)
    is_late = models.BooleanField(default=False)

    def __str__(self):
        return f"Submission - {self.assignment}"