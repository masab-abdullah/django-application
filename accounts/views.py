from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from projects.models import Project
from tasks.models import Task


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        error = "Invalid username or password."

    return render(
        request,
        "accounts/login.html",
        {"error": error},
    )


@login_required
def dashboard_view(request):
    if request.user.role == "manager" or request.user.is_superuser:
        projects = Project.objects.filter(manager=request.user)
        tasks = Task.objects.filter(project__manager=request.user)

        context = {
            "dashboard_type": "manager",
            "projects": projects,
            "tasks": tasks,
            "project_count": projects.count(),
            "task_count": tasks.count(),
            "completed_count": tasks.filter(status="completed").count(),
            "pending_count": tasks.exclude(status="completed").count(),
        }
    else:
        projects = request.user.projects.all()
        tasks = request.user.assigned_tasks.all()

        context = {
            "dashboard_type": "employee",
            "projects": projects,
            "tasks": tasks,
            "project_count": projects.count(),
            "task_count": tasks.count(),
            "completed_count": tasks.filter(status="completed").count(),
            "pending_count": tasks.exclude(status="completed").count(),
        }

    return render(
        request,
        "accounts/dashboard.html",
        context,
    )


@login_required
def logout_view(request):
    logout(request)
    return redirect("login")