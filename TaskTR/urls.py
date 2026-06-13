from django.urls import path, include
from TaskTR import views

urlpatterns = [
    path('tasks_list/', views.TaskListView.as_view(), name="tasks-list"),
    path('task/<int:pk>/', views.TaskDetailView.as_view(), name="tasks-detail"),
]