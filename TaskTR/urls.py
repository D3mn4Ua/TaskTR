from django.urls import path
from TaskTR import views

urlpatterns = [
    path("task_list/", views.TaskListView.as_view(), name="task-list"),
    path("task/<int:pk>/", views.TaskDetailView.as_view(), name="task-detail"),
    path("task_create/", views.TaskCreateView.as_view(), name="task-create"),
    path("update/<int:pk>/", views.TaskUpdateView.as_view(), name="task-update"),
    path("task_delete/<int:pk>/", views.TaskDeleteView.as_view(), name="task-delete"),
    path("edit-comment/<int:pk>/", views.CommentUpdateView.as_view(), name="comment-edit"),
    path("comment_delete/<int:pk>/", views.CommentDeleteView.as_view(), name="comment-delete"),
    path('login/', views.BasicLoginView.as_view(), name='login'),
    path('logout/', views.BasicLogoutView.as_view(), name='logout'),
    path('register/', views.BasicRegistrationView.as_view(), name='register')
]
