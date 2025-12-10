from django.shortcuts import render
def add_task(request):
    if request.method=='POST':
        task_name=request.POST.all()
        Teacher.objects.create()

# Create your views here.
