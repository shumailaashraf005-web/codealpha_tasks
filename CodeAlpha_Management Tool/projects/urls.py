from django.urls import path
from . import views


urlpatterns = [

    # =========================================================
    # HOME
    # =========================================================

    path(
        "",
        views.dashboard_view,
        name="home"
    ),


    # =========================================================
    # DASHBOARD
    # =========================================================

    path(
        "dashboard/",
        views.dashboard_view,
        name="dashboard"
    ),


    # =========================================================
    # AUTHENTICATION
    # =========================================================

    path(
        "register/",
        views.register_view,
        name="register"
    ),

    path(
        "login/",
        views.login_view,
        name="login"
    ),

    path(
        "logout/",
        views.logout_view,
        name="logout"
    ),


    # =========================================================
    # PROJECTS
    # =========================================================

    path(
        "projects/",
        views.projects_view,
        name="projects"
    ),

    path(
        "projects/create/",
        views.create_project_view,
        name="create_project"
    ),

    path(
        "projects/<int:project_id>/",
        views.project_detail_view,
        name="project_detail"
    ),


    # =========================================================
    # PROJECT MEMBERS
    # =========================================================

    path(
        "projects/<int:project_id>/members/add/",
        views.add_project_member_view,
        name="add_project_member"
    ),

    path(
        "members/<int:member_id>/remove/",
        views.remove_project_member_view,
        name="remove_project_member"
    ),


    # =========================================================
    # TASKS
    # =========================================================

    path(
        "projects/<int:project_id>/tasks/create/",
        views.create_task_view,
        name="create_task"
    ),

    path(
        "tasks/<int:task_id>/status/",
        views.update_task_status_view,
        name="update_task_status"
    ),

    path(
        "tasks/<int:task_id>/edit/",
        views.edit_task_view,
        name="edit_task"
    ),

    path(
        "tasks/<int:task_id>/delete/",
        views.delete_task_view,
        name="delete_task"
    ),


    # =========================================================
    # COMMENTS
    # =========================================================

    path(
        "tasks/<int:task_id>/comments/add/",
        views.add_comment_view,
        name="add_comment"
    ),

    path(
        "comments/<int:comment_id>/delete/",
        views.delete_comment_view,
        name="delete_comment"
    ),


    # =========================================================
    # NOTIFICATIONS
    # =========================================================

    path(
        "notifications/",
        views.notifications_view,
        name="notifications"
    ),


    # =========================================================
    # MY TASKS
    # =========================================================

    path(
        "my-tasks/",
        views.my_tasks_view,
        name="my_tasks"
    ),


    # =========================================================
    # PROFILE
    # =========================================================

    path(
        "profile/",
        views.profile_view,
        name="profile"
    ),

    path(
        "profile/edit/",
        views.edit_profile_view,
        name="edit_profile"
    ),

    path(
        "profile/<str:username>/",
        views.user_profile_view,
        name="user_profile"
    ),


    # =========================================================
    # SETTINGS
    # =========================================================

    path(
        "settings/",
        views.settings_view,
        name="settings"
    ),

    path(
        "settings/password/",
        views.change_password_view,
        name="change_password"
    ),

]