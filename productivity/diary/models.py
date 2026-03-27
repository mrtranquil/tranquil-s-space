from django.db import models

class DiaryEntry(models.Model):
    date       = models.DateField(unique=True)
    content    = models.TextField()
    word_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Diary — {self.date}"