
from django.db import models

class Activity(models.Model):
    date   = models.DateField(unique=True,null=True,blank=True)
    points = models.IntegerField(default=0)  
    current_streak=models.IntegerField(default=0)

    def __str__(self):
        return f"{self.date} — {self.points} pts"


class Submission(models.Model):
    TASK  = 'task'
    DIARY = 'diary'
    TYPE_CHOICES = [(TASK, 'Task'), (DIARY, 'Diary')]

    submission_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    ref_id          = models.IntegerField()           # id of the task or diary entry
    title           = models.CharField(max_length=255)
    submitted_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.submission_type} #{self.ref_id} — {self.submitted_at.date()}"