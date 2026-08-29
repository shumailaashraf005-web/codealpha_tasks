
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm

from .models import (
    Profile,
    Project,
    ProjectMember,
    Task,
    Comment,
    Notification,
)


# =========================================================
# NOTIFICATION HELPER
# =========================================================

def create_notification(
    recipient,
    sender=None,
    project=None,
    task=None,
    comment=None,
    message=""
):
    Notification.objects.create(
        recipient=recipient,
        sender=sender,
        project=project,
        task=task,
        comment=comment,
        message=message,
    )


# =========================================================
# AUTHENTICATION
# =========================================================

def register_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(
                request,
                "Passwords do not match."
            )
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(
                request,
                "Username already exists."
            )
            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(
            request,
            "Account created successfully. Please login."
        )

        return redirect("login")

    return render(
        request,
        "registration/register.html"
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect("dashboard")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(
        request,
        "registration/login.html"
    )


@login_required
def logout_view(request):

    logout(request)

    return redirect("login")


# =========================================================
# DASHBOARD
# =========================================================

@login_required
def dashboard_view(request):

    owned_projects = Project.objects.filter(
        owner=request.user
    )

    member_projects = Project.objects.filter(
        members__user=request.user
    )

    projects = (
        owned_projects | member_projects
    ).distinct().order_by("-updated_at")

    total_projects = projects.count()

    total_tasks = Task.objects.filter(
        project__in=projects
    ).count()

    completed_tasks = Task.objects.filter(
        project__in=projects,
        status="done"
    ).count()

    pending_tasks = Task.objects.filter(
        project__in=projects
    ).exclude(
        status="done"
    ).count()

    total_members = ProjectMember.objects.filter(
        project__in=projects
    ).exclude(
        user=request.user
    ).values(
        "user"
    ).distinct().count()

    unread_notifications = Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).count()

    return render(
        request,
        "dashboard.html",
        {
            "projects": projects,
            "total_projects": total_projects,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "total_members": total_members,
            "unread_notifications": unread_notifications,
        }
    )


# =========================================================
# PROJECTS
# =========================================================

@login_required
def create_project_view(request):

    if request.method == "POST":

        name = request.POST.get("name")
        description = request.POST.get("description")

        if name:

            Project.objects.create(
                name=name,
                description=description,
                owner=request.user
            )

            return redirect("dashboard")

    return render(
        request,
        "projects/create_project.html"
    )


@login_required
def projects_view(request):

    projects = Project.objects.filter(
        Q(owner=request.user) |
        Q(members__user=request.user)
    ).distinct().order_by("-updated_at")

    return render(
        request,
        "projects.html",
        {
            "projects": projects
        }
    )


@login_required
def project_detail_view(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id
    )

    is_owner = project.owner == request.user

    is_member = project.members.filter(
        user=request.user
    ).exists()

    if not is_owner and not is_member:
        return redirect("dashboard")

    tasks = project.tasks.select_related(
        "created_by",
        "assigned_to"
    ).prefetch_related(
        "comments__user"
    ).order_by("-created_at")

    members = project.members.select_related(
        "user"
    )

    project_users = User.objects.exclude(
        id=request.user.id
    )

    return render(
        request,
        "projects/project_detail.html",
        {
            "project": project,
            "tasks": tasks,
            "members": members,
            "project_users": project_users,
        }
    )


# =========================================================
# PROJECT MEMBERS
# =========================================================

@login_required
def add_member_view(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == "POST":

        user_id = request.POST.get("user_id")

        if user_id:

            user = get_object_or_404(
                User,
                id=user_id
            )

            ProjectMember.objects.get_or_create(
                project=project,
                user=user
            )

            if user != request.user:

                create_notification(
                    recipient=user,
                    sender=request.user,
                    project=project,
                    message=(
                        f"{request.user.username} added you "
                        f"to project '{project.name}'."
                    )
                )

        return redirect(
            "project_detail",
            project_id=project.id
        )

    return redirect(
        "project_detail",
        project_id=project.id
    )


@login_required
def add_project_member_view(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == "POST":

        user_id = request.POST.get("user_id")

        if user_id:

            user = get_object_or_404(
                User,
                id=user_id
            )

            if not ProjectMember.objects.filter(
                project=project,
                user=user
            ).exists():

                ProjectMember.objects.create(
                    project=project,
                    user=user
                )

                create_notification(
                    recipient=user,
                    sender=request.user,
                    project=project,
                    message=(
                        f"You were added to the project "
                        f"'{project.name}'."
                    )
                )

        return redirect(
            "project_detail",
            project_id=project.id
        )

    return redirect(
        "project_detail",
        project_id=project.id
    )


@login_required
def remove_project_member_view(request, member_id):

    member = get_object_or_404(
        ProjectMember,
        id=member_id,
        project__owner=request.user
    )

    project_id = member.project.id

    if request.method == "POST":

        member.delete()

    return redirect(
        "project_detail",
        project_id=project_id
    )


# =========================================================
# TASKS
# =========================================================

@login_required
def create_task_view(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == "POST":

        title = request.POST.get("title")
        description = request.POST.get("description")
        assigned_to_id = request.POST.get("assigned_to")
        status = request.POST.get("status", "todo")
        priority = request.POST.get("priority", "medium")
        due_date = request.POST.get("due_date")

        assigned_to = None

        if assigned_to_id:

            assigned_to = get_object_or_404(
                User,
                id=assigned_to_id,
                project_memberships__project=project
            )

        if title:

            task = Task.objects.create(
                project=project,
                title=title,
                description=description,
                created_by=request.user,
                assigned_to=assigned_to,
                status=status,
                priority=priority,
                due_date=due_date or None
            )

            if (
                assigned_to
                and assigned_to != request.user
            ):

                create_notification(
                    recipient=assigned_to,
                    sender=request.user,
                    project=project,
                    task=task,
                    message=(
                        f"{request.user.username} assigned you "
                        f"the task '{task.title}'."
                    )
                )

            return redirect(
                "project_detail",
                project_id=project.id
            )

    members = User.objects.filter(
        project_memberships__project=project
    ).exclude(
        id=request.user.id
    )

    return render(
        request,
        "projects/create_task.html",
        {
            "project": project,
            "members": members,
        }
    )


@login_required
def update_task_status_view(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id
    )

    is_owner = task.project.owner == request.user

    is_assigned = task.assigned_to == request.user

    if not is_owner and not is_assigned:
        return redirect("dashboard")

    if request.method == "POST":

        status = request.POST.get("status")

        valid_statuses = [
            "todo",
            "in_progress",
            "done"
        ]

        if status in valid_statuses:

            task.status = status
            task.save()

        return redirect(
            "project_detail",
            project_id=task.project.id
        )

    return redirect(
        "project_detail",
        project_id=task.project.id
    )


@login_required
def edit_task_view(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    project = task.project

    if request.method == "POST":

        title = request.POST.get("title")
        description = request.POST.get("description")
        status = request.POST.get("status")
        priority = request.POST.get("priority")
        due_date = request.POST.get("due_date")
        assigned_to_id = request.POST.get("assigned_to")

        if title:

            task.title = title
            task.description = description
            task.status = status
            task.priority = priority
            task.due_date = due_date or None

            if assigned_to_id:

                task.assigned_to = get_object_or_404(
                    User,
                    id=assigned_to_id,
                    project_memberships__project=project
                )

            else:

                task.assigned_to = None

            task.save()

            return redirect(
                "project_detail",
                project_id=project.id
            )

    members = User.objects.filter(
        project_memberships__project=project
    )

    return render(
        request,
        "projects/edit_task.html",
        {
            "task": task,
            "project": project,
            "members": members,
        }
    )


@login_required
def delete_task_view(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    project_id = task.project.id

    if request.method == "POST":

        task.delete()

        return redirect(
            "project_detail",
            project_id=project_id
        )

    return redirect(
        "project_detail",
        project_id=project_id
    )


# =========================================================
# COMMENTS
# =========================================================

@login_required
def add_comment_view(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id
    )

    project = task.project

    is_owner = project.owner == request.user

    is_member = project.members.filter(
        user=request.user
    ).exists()

    if not is_owner and not is_member:
        return redirect("dashboard")

    if request.method == "POST":

        content = request.POST.get(
            "content",
            ""
        ).strip()

        if content:

            comment = Comment.objects.create(
                task=task,
                user=request.user,
                content=content
            )

            if (
                task.assigned_to
                and task.assigned_to != request.user
            ):

                create_notification(
                    recipient=task.assigned_to,
                    sender=request.user,
                    project=project,
                    task=task,
                    comment=comment,
                    message=(
                        f"{request.user.username} commented "
                        f"on your task '{task.title}'."
                    )
                )

    return redirect(
        "project_detail",
        project_id=project.id
    )


@login_required
def delete_comment_view(request, comment_id):

    comment = get_object_or_404(
        Comment,
        id=comment_id,
        user=request.user
    )

    project_id = comment.task.project.id

    if request.method == "POST":

        comment.delete()

    return redirect(
        "project_detail",
        project_id=project_id
    )


# =========================================================
# NOTIFICATIONS
# =========================================================

@login_required
def notifications_view(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    ).select_related(
        "sender",
        "project",
        "task",
        "comment"
    ).order_by("-created_at")

    notifications.filter(
        is_read=False
    ).update(
        is_read=True
    )

    return render(
        request,
        "notifications.html",
        {
            "notifications": notifications
        }
    )


# =========================================================
# MY TASKS
# =========================================================

@login_required
def my_tasks_view(request):

    tasks = Task.objects.filter(
        assigned_to=request.user
    ).select_related(
        "project"
    ).order_by("-created_at")

    return render(
        request,
        "my_tasks.html",
        {
            "tasks": tasks
        }
    )


# =========================================================
# PROFILE
# =========================================================

@login_required
def profile_view(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    return render(
        request,
        "projects/profile.html",
        {
            "profile_user": request.user,
            "profile": profile,
        }
    )


@login_required
def user_profile_view(request, username):

    profile_user = get_object_or_404(
        User,
        username=username
    )

    profile = get_object_or_404(
        Profile,
        user=profile_user
    )

    return render(
        request,
        "projects/profile.html",
        {
            "profile_user": profile_user,
            "profile": profile,
        }
    )


@login_required
def edit_profile_view(request):

    profile = request.user.profile

    if request.method == "POST":

        bio = request.POST.get(
            "bio",
            ""
        ).strip()

        profile.bio = bio

        if request.FILES.get("profile_picture"):

            profile.profile_picture = request.FILES[
                "profile_picture"
            ]

        profile.save()

        messages.success(
            request,
            "Profile updated successfully."
        )

        return redirect(
            "user_profile",
            username=request.user.username
        )

    return render(
        request,
        "edit_profile.html",
        {
            "profile": profile
        }
    )


# =========================================================
# SETTINGS
# =========================================================

@login_required
def settings_view(request):

    return render(
        request,
        "projects/settings.html"
    )


@login_required
def change_password_view(request):

    if request.method == "POST":

        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(
                request,
                user
            )

            messages.success(
                request,
                "Your password has been changed successfully."
            )

            return redirect("settings")

    else:

        form = PasswordChangeForm(
            request.user
        )

    return render(
        request,
        "projects/change_password.html",
        {
            "form": form
        }
    )

