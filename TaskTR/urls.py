from django.urls import path
from TaskTR import views

urlpatterns = [
    path("task_list/", views.TaskListView.as_view(), name="task-list"),
    path("task/<int:pk>/", views.TaskDetailView.as_view(), name="task-detail"),
    path("task_create/", views.TaskCreateView.as_view(), name="task-create"),
    path("update/<int:pk>/", views.TaskUpdateView.as_view(), name="task-update"),
    path("delete/<int:pk>/", views.TaskDeleteView.as_view(), name="task-delete"),
]