from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path(
    'cart/increase/<int:product_id>/',
    views.increase_cart,
    name='increase_cart'
),

path(
    'cart/decrease/<int:product_id>/',
    views.decrease_cart,
    name='decrease_cart'
),

path(
    'cart/remove/<int:product_id>/',
    views.remove_from_cart,
    name='remove_from_cart'
),
path(
    'checkout/',
    views.checkout,
    name='checkout'
),
path(
    'order-success/<int:order_id>/',
    views.order_success,
    name='order_success'
),
path('register/', views.register, name='register'),
path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
path('account/', views.account, name='account'),
path(
    'order/<int:order_id>/',
    views.order_detail,
    name='order_detail'
),
path(
    'wishlist/<int:product_id>/',
    views.toggle_wishlist,
    name='toggle_wishlist'
),
path(
    'wishlist/',
    views.wishlist,
    name='wishlist'
),
]