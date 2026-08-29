from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Product, Order, OrderItem, Wishlist


def home(request):
    products = Product.objects.all()

    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')

    if search_query:
        products = products.filter(
            name__icontains=search_query
        )

    if category:
        products = products.filter(
            category=category
        )

    categories = Product.objects.values_list(
        'category',
        flat=True
    ).distinct()

    return render(
        request,
        'store/index.html',
        {
            'products': products,
            'categories': categories,
            'search_query': search_query,
            'selected_category': category,
        }
    )


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)

    cart = request.session.get('cart', {})

    cart_count = sum(cart.values())

    return render(
        request,
        'store/product_detail.html',
        {
            'product': product,
            'cart_count': cart_count,
        }
    )


def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    cart = request.session.get('cart', {})

    product_id_str = str(product_id)

    current_quantity = cart.get(product_id_str, 0)

    # Check stock
    if current_quantity >= product.stock:
        return redirect(
            'product_detail',
            product_id=product_id
        )

    cart[product_id_str] = current_quantity + 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def cart(request):
    cart_data = request.session.get('cart', {})

    products = Product.objects.filter(
        id__in=cart_data.keys()
    )

    cart_items = []
    total = 0

    for product in products:
        quantity = cart_data.get(str(product.id), 0)
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    return render(
        request,
        'store/cart.html',
        {
            'cart_items': cart_items,
            'total': total,
        }
    )


def increase_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    # Check product stock
    product = Product.objects.get(id=product_id)

    if product_id in cart:

        if cart[product_id] < product.stock:
            cart[product_id] += 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def decrease_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:

        if cart[product_id] > 1:
            cart[product_id] -= 1
        else:
            del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')
def checkout(request):
    cart_data = request.session.get('cart', {})

    products = Product.objects.filter(
        id__in=cart_data.keys()
    )

    cart_items = []
    total = 0

    for product in products:
        quantity = cart_data.get(str(product.id), 0)
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    if request.method == 'POST':

        # Check stock before creating order
        for item in cart_items:

            product = item['product']
            quantity = item['quantity']

            if quantity > product.stock:
                return redirect('cart')

        customer_name = request.POST.get('customer_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')

        order = Order.objects.create(
            customer_name=customer_name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            total_amount=total
        )

        # Create order items and decrease stock
        for item in cart_items:

            product = item['product']
            quantity = item['quantity']

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

            # Decrease product stock
            product.stock -= quantity
            product.save()

        # Clear cart
        request.session['cart'] = {}
        request.session.modified = True

        return redirect(
            'order_success',
            order_id=order.id
        )


    return render(
        request,
        'store/checkout.html',
        {
            'cart_items': cart_items,
            'total': total,
        }
    )


def toggle_wishlist(request, product_id):

    if not request.user.is_authenticated:
        return redirect('login')

    product = Product.objects.get(id=product_id)

    wishlist_item = Wishlist.objects.filter(
        user=request.user,
        product=product
    ).first()

    if wishlist_item:
        wishlist_item.delete()
    else:
        Wishlist.objects.create(
            user=request.user,
            product=product
        )

    return redirect(
        'product_detail',
        product_id=product_id
    )


def wishlist(request):

    if not request.user.is_authenticated:
        return redirect('login')

    wishlist_items = Wishlist.objects.filter(
        user=request.user
    ).select_related('product')

    return render(
        request,
        'store/wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )


def order_success(request, order_id):
    order = Order.objects.get(id=order_id)

    return render(
        request,
        'store/order_success.html',
        {'order': order}
    )
def register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Check password
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        # Check existing username
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(
            request,
            'Account created successfully. Please login.'
        )

        return redirect('login')

    return render(request, 'store/register.html')
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                'Login successful!'
            )

            return redirect('wishlist')

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

            return redirect('login')

    return render(
        request,
        'store/login.html'
    )
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out successfully.'
    )

    return redirect('home')
def account(request):

    # User login hai ya nahi check karein
    if not request.user.is_authenticated:
        return redirect('login')

    # Sirf current user ke orders
    orders = Order.objects.filter(
        email=request.user.email
    ).order_by('-created_at')

    return render(
        request,
        'store/account.html',
        {
            'orders': orders,
        }
    )
def order_detail(request, order_id):

    if not request.user.is_authenticated:
        return redirect('login')

    order = Order.objects.get(
        id=order_id,
        email=request.user.email
    )

    order_items = order.items.all()

    for item in order_items:
        item.subtotal = item.price * item.quantity

    return render(
        request,
        'store/order_detail.html',
        {
            'order': order,
            'order_items': order_items,
        }
    )