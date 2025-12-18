from django.shortcuts import render
from . models import *

# Create your views here.
def teacher(request):
    teacher=Teacher.objects.all()
    return render(request,'teacher.html',{'td':teacher})

def subject(request):
    subject=Subject.objects.all()
    return render(request,'subject.html',{'sd':subject})

def students(request):
    student=Student.objects.select_related('teacher').prefetch_related('subject')
    return render(request,'students.html',{'stud':student})

def profile(request):
    profiles = Profile.objects.select_related('student')
    return render(request, 'profile.html', {'profiles': profiles})
