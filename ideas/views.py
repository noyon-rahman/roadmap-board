from django import forms
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from ideas.models import Idea


class IdeaForm(forms.ModelForm):
    class Meta:
        model = Idea
        fields = ["title", "description"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 6}),
        }


def hello(request):
  return HttpResponse("Hello, from Roadmap Board!")


def idea_list(request):
    ideas = Idea.objects.all()
    status = request.GET.get("status") or ""
    if status:
        ideas = ideas.filter(status=status)
    return render(
        request,
        "ideas/index.html",
        {"ideas": ideas, "current_status": status},
    )


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    statuses = [value for value, _ in Idea.Status.choices]
    status_index = statuses.index(idea.status) if idea.status in statuses else 0
    steps = [
        {
            "label": label,
            "reached": index <= status_index,
            "current": index == status_index,
        }
        for index, (value, label) in enumerate(Idea.Status.choices)
    ]
    return render(
        request,
        "ideas/detail.html",
        {"idea": idea, "steps": steps},
    )


def idea_new(request):
    if request.method == "POST":
        form = IdeaForm(request.POST)
        if form.is_valid():
            idea = form.save()
            return redirect("idea_detail", pk=idea.pk)
    else:
        form = IdeaForm()
    return render(request, "ideas/new.html", {"form": form})
