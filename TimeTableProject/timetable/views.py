from django.shortcuts import render
from .models import TimeSlot

def timetable(request):
    slots = TimeSlot.objects.all()
    return render(request, 'timetable.html', {'slots': slots})