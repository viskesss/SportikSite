from django.contrib import admin
from .models import TrainingSession

@admin.register(TrainingSession)
class TrainingSessionAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'day_of_week', 'start_time', 'end_time')
    list_filter = ('day_of_week', 'instructor')
    search_fields = ('title', 'instructor')
