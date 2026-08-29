from django.urls import path
from . import views


urlpatterns = [
    path('', views.home_view, name='home'),

    path('register/', views.register_view, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path(
        'post/create/',
        views.create_post_view,
        name='create_post'
    ),
    path(
    'post/<int:post_id>/',
    views.post_detail_view,
    name='post_detail'
),

    path(
        'post/<int:post_id>/edit/',
        views.edit_post_view,
        name='edit_post'
    ),

    path(
        'post/<int:post_id>/delete/',
        views.delete_post_view,
        name='delete_post'
    ),
    path(
    'post/<int:post_id>/comment/',
    views.add_comment_view,
    name='add_comment'
),

path(
    'comment/<int:comment_id>/delete/',
    views.delete_comment_view,
    name='delete_comment'
),
path(
    'post/<int:post_id>/like/',
    views.like_post,
    name='like_post'
),
path(
    'profile/edit/',
    views.edit_profile_view,
    name='edit_profile'
),
path(
    'search/',
    views.search_users_view,
    name='search_users'
),

path(
    'profile/<str:username>/',
    views.profile_view,
    name='profile'
),
path(
    'profile/<str:username>/follow/',
    views.follow_user_view,
    name='follow_user'
),
# User Profile
path(
    'profile/<str:username>/followers/',
    views.followers_view,
    name='followers'
),

path(
    'profile/<str:username>/following/',
    views.following_view,
    name='following'
),
path(
    'notifications/',
    views.notifications_view,
    name='notifications'
),
]