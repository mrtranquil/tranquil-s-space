from django.contrib import admin
from .models import Task, Bullets

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'planned_date', 'completed_status', 'carry_forward_status')


@admin.register(Bullets)
class BulletsAdmin(admin.ModelAdmin):
    list_display = ('id', 'task', 'text')