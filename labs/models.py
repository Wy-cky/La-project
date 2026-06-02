from django.db import models
from core.models import StudentProfile

# Import ClassUnit using string to avoid circular import
class Group(models.Model):
    unit = models.ForeignKey('units.ClassUnit', on_delete=models.CASCADE)
    members = models.ManyToManyField(StudentProfile, limit_choices_to=2)

    def __str__(self):
        return f"Group {self.id} - {self.unit.code}"


class Lab(models.Model):
    unit = models.ForeignKey('units.ClassUnit', on_delete=models.CASCADE)
    code = models.CharField(max_length=20)
    description = models.TextField()
    created_by = models.ForeignKey('core.User', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.code} ({self.unit.code})"


class WeeklyAssignment(models.Model):
    unit = models.ForeignKey('units.ClassUnit', on_delete=models.CASCADE)
    week = models.IntegerField()
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    lab = models.ForeignKey(Lab, on_delete=models.CASCADE)
    deadline = models.DateTimeField()

    class Meta:
        unique_together = ('unit', 'week', 'group')

    def __str__(self):
        return f"Week {self.week} - {self.group}"