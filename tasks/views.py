from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Task
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {"tasks": tasks})

def task_add(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tasks:list")
    else:
        form = TaskForm()
    
    return render(request, "tasks/task_add.html",
                    {"form":form})

def task_delete(request, id:int):
    task = get_object_or_404(Task, pk=id)

    if request.method == "POST":
        task.delete()
        return redirect("tasks:list")
    
    return render(request, "tasks/task_delete_confirm.html", {"task":task})
