from django.urls import path
from . import views

app_name = "tasks"

ulrpatterns = [
    path("", views.task_list, name="list"),
    path("add/", views.task_add, name="add"),
    path("delete/<int:id>/", views.task_delete, name="delete"),
]