from django.db import models
from submissions.models import Submission
from core.models import StudentProfile, User

class Grade(models.Model):
    submission = models.ForeignKey(Submission, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    feedback = models.TextField(blank=True)
    graded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    graded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('submission', 'student')

    def __str__(self):
        return f"{self.student.student_id} - {self.score}"