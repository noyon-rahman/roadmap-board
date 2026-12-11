from django.urls import path
from . import views

urlpatterns = [
  path("", views.idea_list, name="idea_list"),
  path("ideas/new/", views.idea_new, name="idea_new"),
  path("ideas/<int:pk>/", views.idea_detail, name="idea_detail"),
]
