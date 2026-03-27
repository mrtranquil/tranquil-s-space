from django.contrib import admin
from .models import Activity
admin.site.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display={"id","date","points","current_streak"}

# Register your models here.
