from django.db import models

# Create your models here.
class Idea(models.Model):
  class Status(models.TextChoices):
    OPEN = "open", "Open"
    PLANNED = "planned", "Planned"
    IN_PROGRESS = "in_progress", "In Progress",
    DONE = "done", "Done"
  
  title = models.CharField(max_length=120)
  description = models.TextField(blank=True)
  status = models.CharField(
    max_length=20, choices=Status.choices, default=Status.OPEN
  )
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title