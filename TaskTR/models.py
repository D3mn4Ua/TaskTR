from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):

    STATUS_CHOICES = [
        ('todo', 'To Do'),
        ('in-prgs', 'In Progress'),
        ('cmpl', 'Completed'),
    ]

    PRIORITY_CHOICES = [
        ('unncsr', 'Unnecessary'),
        ('ncsr', 'Necessary'),
        ('urgnt', 'Urgent'),
    ]

    title = models.CharField(max_length=63)
    description = models.TextField()
    status = models.CharField(max_length=31, choices=STATUS_CHOICES, default="todo")
    priority = models.CharField(max_length=31, choices=PRIORITY_CHOICES, default="ncsr")
    due_date = models.DateTimeField(null=True, blank=True)
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name="creator")
    