from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import (
    Profile,
    Post,
    Comment,
    Like,
    Follow,
    Notification,
)


# ============================================================
# HOME
# ============================================================

@login_required
def home_view(request):

    posts = Post.objects.all().select_related(
        'author'
    ).prefetch_related(
        'comments',
        'likes'
    ).order_by('-created_at')

    paginator = Paginator(posts, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'home.html',
        {
            'posts': page_obj,
            'page_obj': page_obj,
        }
    )


# ============================================================
# REGISTER
# ============================================================

def register_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get(
            'confirm_password',
            ''
        )

        if not username or not password:
            return render(
                request,
                'register.html',
                {
                    'error': 'Username and password are required.'
                }
            )

        if password != confirm_password:
            return render(
                request,
                'register.html',
                {
                    'error': 'Passwords do not match.'
                }
            )

        if User.objects.filter(
            username=username
        ).exists():

            return render(
                request,
                'register.html',
                {
                    'error': 'Username already exists.'
                }
            )

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Profile.objects.get_or_create(
            user=user
        )

        login(request, user)

        return redirect('home')

    return render(
        request,
        'register.html'
    )


# ============================================================
# LOGIN
# ============================================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        username = request.POST.get(
            'username',
            ''
        ).strip()

        password = request.POST.get(
            'password',
            ''
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('home')

        return render(
            request,
            'login.html',
            {
                'error': 'Invalid username or password.'
            }
        )

    return render(
        request,
        'login.html'
    )


# ============================================================
# LOGOUT
# ============================================================

@login_required
def logout_view(request):

    logout(request)

    return redirect('login')


# ============================================================
# CREATE POST
# ============================================================

@login_required
def create_post_view(request):

    if request.method == 'POST':

        content = request.POST.get(
            'content',
            ''
        ).strip()

        if content:

            Post.objects.create(
                author=request.user,
                content=content
            )

            return redirect('home')

    return render(
        request,
        'create_post.html'
    )


# ============================================================
# EDIT POST
# ============================================================

@login_required
def edit_post_view(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.author != request.user:
        return redirect('home')

    if request.method == 'POST':

        content = request.POST.get(
            'content',
            ''
        ).strip()

        if content:

            post.content = content
            post.save()

            return redirect('home')

    return render(
        request,
        'edit_post.html',
        {
            'post': post
        }
    )


# ============================================================
# DELETE POST
# ============================================================

@login_required
def delete_post_view(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.author == request.user:

        if request.method == 'POST':
            post.delete()

    return redirect(
        request.POST.get(
            'next',
            'home'
        )
    )


# ============================================================
# ADD COMMENT
# ============================================================

@login_required
def add_comment_view(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if request.method == 'POST':

        content = request.POST.get(
            'content',
            ''
        ).strip()

        if content:

            comment = Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )

            if post.author != request.user:

                Notification.objects.create(
                    recipient=post.author,
                    sender=request.user,
                    notification_type='comment',
                    post=post,
                    comment=comment
                )

    return redirect(
        request.POST.get(
            'next',
            'home'
        )
    )


# ============================================================
# DELETE COMMENT
# ============================================================

@login_required
def delete_comment_view(request, comment_id):

    comment = get_object_or_404(
        Comment,
        id=comment_id
    )

    if comment.author == request.user:

        if request.method == 'POST':
            comment.delete()

    return redirect(
        request.POST.get(
            'next',
            'home'
        )
    )


# ============================================================
# LIKE POST
# ============================================================

@login_required
def like_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    like = Like.objects.filter(
        post=post,
        user=request.user
    )

    if like.exists():

        like.delete()

    else:

        Like.objects.create(
            post=post,
            user=request.user
        )

        if post.author != request.user:

            Notification.objects.create(
                recipient=post.author,
                sender=request.user,
                notification_type='like',
                post=post
            )

    return redirect(
        request.POST.get(
            'next',
            'home'
        )
    )


# ============================================================
# PROFILE
# ============================================================

@login_required
def profile_view(request, username):

    profile_user = get_object_or_404(
        User,
        username=username
    )

    profile, created = Profile.objects.get_or_create(
        user=profile_user
    )

    posts = Post.objects.filter(
        author=profile_user
    ).select_related(
        'author'
    ).prefetch_related(
        'comments',
        'likes'
    ).order_by('-created_at')

    paginator = Paginator(
        posts,
        5
    )

    page_number = request.GET.get(
        'page'
    )

    page_obj = paginator.get_page(
        page_number
    )

    is_following = Follow.objects.filter(
        follower=request.user,
        following=profile_user
    ).exists()

    followers_count = Follow.objects.filter(
        following=profile_user
    ).count()

    following_count = Follow.objects.filter(
        follower=profile_user
    ).count()

    return render(
        request,
        'profile.html',
        {
            'profile_user': profile_user,
            'profile': profile,
            'posts': page_obj,
            'page_obj': page_obj,
            'is_following': is_following,
            'followers_count': followers_count,
            'following_count': following_count,
        }
    )


# ============================================================
# FOLLOW / UNFOLLOW
# ============================================================

@login_required
def follow_user_view(request, username):

    profile_user = get_object_or_404(
        User,
        username=username
    )

    if profile_user == request.user:
        return redirect(
            'profile',
            username=username
        )

    follow = Follow.objects.filter(
        follower=request.user,
        following=profile_user
    )

    if follow.exists():

        follow.delete()

    else:

        Follow.objects.create(
            follower=request.user,
            following=profile_user
        )

        Notification.objects.create(
            recipient=profile_user,
            sender=request.user,
            notification_type='follow'
        )

    return redirect(
        'profile',
        username=username
    )


# ============================================================
# EDIT PROFILE
# ============================================================

@login_required
def edit_profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        bio = request.POST.get(
            'bio',
            ''
        ).strip()

        profile.bio = bio

        if request.FILES.get(
            'profile_picture'
        ):

            profile.profile_picture = request.FILES[
                'profile_picture'
            ]

        profile.save()

        return redirect(
            'profile',
            username=request.user.username
        )

    return render(
        request,
        'edit_profile.html',
        {
            'profile': profile
        }
    )


# ============================================================
# FOLLOWERS
# ============================================================

@login_required
def followers_view(request, username):

    profile_user = get_object_or_404(
        User,
        username=username
    )

    followers = User.objects.filter(
        following__following=profile_user
    ).distinct().order_by(
        'username'
    )

    return render(
        request,
        'followers.html',
        {
            'profile_user': profile_user,
            'followers': followers,
        }
    )


# ============================================================
# FOLLOWING
# ============================================================

@login_required
def following_view(request, username):

    profile_user = get_object_or_404(
        User,
        username=username
    )

    following = User.objects.filter(
        followers__follower=profile_user
    ).distinct().order_by(
        'username'
    )

    return render(
        request,
        'following.html',
        {
            'profile_user': profile_user,
            'following': following,
        }
    )


# ============================================================
# NOTIFICATIONS
# ============================================================

@login_required
def notifications_view(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    ).select_related(
        'sender',
        'post',
        'comment'
    ).order_by('-created_at')

    notifications.filter(
        is_read=False
    ).update(
        is_read=True
    )

    return render(
        request,
        'notifications.html',
        {
            'notifications': notifications
        }
    )


# ============================================================
# SEARCH USERS
# ============================================================

@login_required
def search_users_view(request):

    query = request.GET.get(
        'q',
        ''
    ).strip()

    users = User.objects.none()

    if query:

        users = User.objects.filter(
            username__icontains=query
        ).exclude(
            id=request.user.id
        ).select_related(
            'profile'
        ).order_by(
            'username'
        )

    return render(
        request,
        'search_users.html',
        {
            'query': query,
            'users': users,
        }
    )
# ============================================================
# POST DETAIL
# ============================================================

@login_required
def post_detail_view(request, post_id):

    post = get_object_or_404(
        Post.objects.select_related(
            'author'
        ).prefetch_related(
            'comments__author',
            'likes__user'
        ),
        id=post_id
    )

    return render(
        request,
        'post_detail.html',
        {
            'post': post,
        }
    )