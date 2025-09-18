from django.db import models

class MiniProject(models.Model):
    PRIORITY_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]

    STATUS_CHOICES = [
        ('assigned', 'Assigned'),
        ('inprogress', 'In Progress'),
        ('complete', 'Complete'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    assigned_trainee = models.CharField(max_length=100)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='assigned')
    due_date = models.DateField()

    def __str__(self):
        return self.title
