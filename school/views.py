from django.http import HttpResponse
from django.shortcuts import redirect,render
from teachers.models import Teacher
def index(request):
    tasks=Teacher.objects.all()
    context={
        'tasks':tasks
    }
    return render(request,'index.html',context)