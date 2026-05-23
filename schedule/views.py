from django.shortcuts import render
from .models import TrainingSession

def schedule_view(request):
    days = TrainingSession.DAYS_OF_WEEK
    schedule = {}
    for code, name in days:
        sessions = TrainingSession.objects.filter(day_of_week=code).order_by('start_time')
        if sessions.exists():
            schedule[name] = sessions
            
    return render(request, 'schedule/index.html', {'schedule': schedule})
