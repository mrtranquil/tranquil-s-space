from django.db import models

class Task(models.Model):

    title = models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    planned_date=models.DateField(null=True,blank=True)
    original_planned_date = models.DateField(null=True, blank=True)
    completed_status=models.BooleanField(default=False)
    completed_at=models.DateField(null=True,blank=True)
    carry_forward_status=models.BooleanField(default=False)
    carry_forward_from=models.DateTimeField(null=True,blank=True)
    def __str__(self):
        return self.title
class Bullets(models.Model):
    task=models.ForeignKey(Task,on_delete=models.CASCADE,related_name="bullets")
    text=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.text