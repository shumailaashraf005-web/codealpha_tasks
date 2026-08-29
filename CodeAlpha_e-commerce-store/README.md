# 🛍️ E-Shop — Django E-Commerce Store

A modern and responsive **E-Commerce Web Application** built with **Django**. E-Shop provides a complete online shopping experience with product browsing, search and category filtering, shopping cart management, checkout, order tracking, user authentication, wishlist functionality, stock management, and Django Admin order management.

---

## 📌 Project Overview

**E-Shop** is a full-stack e-commerce project developed using Django and a responsive HTML/CSS frontend.

The application allows customers to:

* Browse products
* Search products
* Filter products by category
* View detailed product information
* Add products to a shopping cart
* Increase, decrease, and remove cart items
* Complete checkout
* Place orders
* View order confirmation
* View previous orders from their account
* View individual order details
* Add products to a wishlist
* Manage their account through authentication

Administrators can manage products, inventory, wishlists, and customer orders through Django's built-in administration panel.

---

## ✨ Features

### 🛒 Shopping

* Product listing
* Product detail pages
* Product images
* Product descriptions
* Product pricing
* Stock availability
* Add to Cart
* Increase cart quantity
* Decrease cart quantity
* Remove items from cart
* Automatic cart total calculation

### 🔍 Product Discovery

* Product search
* Category filtering
* Featured products section
* Product categories
* Responsive product cards

### ❤️ Wishlist

* Add products to wishlist
* Remove products from wishlist
* User-specific wishlist
* Login protection for wishlist functionality

### 👤 User Authentication

* User registration
* User login
* User logout
* Authentication-protected account
* Personalized welcome message
* Customer order history

### 📦 Checkout & Orders

* Customer information form
* Full name
* Email address
* Phone number
* Delivery address
* City
* Order summary
* Order confirmation page
* Unique order number
* Order total
* Order status

### 📋 Order Management

Customers can view:

* Order number
* Order date
* Order status
* Customer information
* Ordered products
* Product quantity
* Product price
* Item subtotal
* Total order amount

### 📊 Inventory Management

* Product stock tracking
* Stock validation when adding products to cart
* Stock validation during checkout
* Automatic stock reduction after successful order placement
* Out-of-stock product handling

### ⚙️ Django Admin

Administrators can manage:

* Products
* Product images
* Product categories
* Product prices
* Product stock
* Orders
* Order status
* Order items
* Customer information
* Wishlists

Order items are displayed directly inside the Order administration page using an inline interface.

### 📱 Responsive Design

The website is designed to work across:

* Desktop
* Laptop
* Tablet
* Mobile devices

The interface includes responsive navigation, product layouts, forms, cards, and mobile-friendly sections.

---

## 🛠️ Technologies Used

### Backend

* Python
* Django

### Frontend

* HTML5
* CSS3
* Django Templates
* Responsive CSS
* Google Fonts

### Database

* SQLite

### Other

* Pillow
* Django Sessions
* Django Authentication
* Django Admin
* Media file handling

---

## 📁 Project Structure

```text
e-commerce-store/
│
├── .venv/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── store/
│   ├── migrations/
│   ├── templates/
│   │   └── store/
│   │       ├── index.html
│   │       ├── product_detail.html
│   │       ├── cart.html
│   │       ├── checkout.html
│   │       ├── order_success.html
│   │       ├── order_detail.html
│   │       ├── account.html
│   │       ├── login.html
│   │       ├── register.html
│   │       └── wishlist.html
│   │
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── apps.py
│
├── static/
│   └── css/
│       └── style.css
│
├── media/
│   └── products/
│
├── db.sqlite3
├── manage.py
└── README.md
```

---

## 🗄️ Database Models

The project contains four main models.

### Product

Stores product information including:

* Name
* Category
* Description
* Price
* Image
* Stock
* Creation date

### Order

Stores customer order information including:

* Customer name
* Email
* Phone
* Address
* City
* Total amount
* Order status
* Creation date

### OrderItem

Stores individual products belonging to an order:

* Order
* Product
* Quantity
* Price

### Wishlist

Stores products saved by authenticated users:

* User
* Product
* Creation date

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd e-commerce-store
```

---

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

---

### 3. Activate the Virtual Environment

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell execution policy requires it:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate:

```powershell
.venv\Scripts\Activate.ps1
```

---

### 4. Install Dependencies

Install Django:

```bash
python -m pip install django
```

Install Pillow for product images:

```bash
python -m pip install Pillow
```

---

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

### 6. Create an Admin Account

```bash
python manage.py createsuperuser
```

Follow the instructions to create your administrator account.

---

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the website:

```text
http://127.0.0.1:8000/
```

---

## 🔐 Admin Panel

Open:

```text
http://127.0.0.1:8000/admin/
```

From the Django Admin Panel, administrators can:

* Add products
* Upload product images
* Update product prices
* Update stock
* Manage orders
* Change order status
* View order items
* Manage wishlists

---

## 🛍️ Main Application URLs

| Page           | URL                    |
| -------------- | ---------------------- |
| Home           | `/`                    |
| Product Detail | `/product/<id>/`       |
| Cart           | `/cart/`               |
| Checkout       | `/checkout/`           |
| Login          | `/login/`              |
| Register       | `/register/`           |
| Logout         | `/logout/`             |
| Account        | `/account/`            |
| Wishlist       | `/wishlist/`           |
| Order Detail   | `/order/<id>/`         |
| Order Success  | `/order-success/<id>/` |
| Admin          | `/admin/`              |

---

## 📦 Example Products

The project includes example products such as:

### Smart Watch

* Category: Electronics
* Price: Rs. 5000.00

### Classic Cotton T-Shirt

* Category: Fashion
* Price: Rs. 2500.00

### Classic Sports Shoes

* Category: Footwear
* Price: Rs. 4500.00

Product images are stored in the project's media directory and managed through Django Admin.

---

## 🧪 Project Verification

The application has been tested for the main customer shopping flow:

* ✅ Home page loads successfully
* ✅ Product images display correctly
* ✅ Product detail page works
* ✅ Search functionality works
* ✅ Category filtering works
* ✅ Add to Cart works
* ✅ Cart quantity controls work
* ✅ Remove from Cart works
* ✅ Checkout page works
* ✅ Customer information can be submitted
* ✅ Orders are created successfully
* ✅ Order confirmation page works
* ✅ Product stock decreases after ordering
* ✅ Account page displays customer orders
* ✅ Order detail page displays order items
* ✅ Login works
* ✅ Registration works
* ✅ Logout works
* ✅ Wishlist authentication works
* ✅ Wishlist page works
* ✅ Django Admin works
* ✅ Order items are visible in Admin
* ✅ Responsive/mobile layout implemented
* ✅ Django system check passes successfully

System verification command:

```bash
python manage.py check
```

Expected result:

```text
System check identified no issues (0 silenced).
```

---

## 🔄 Customer Shopping Flow

```text
Home
  ↓
Browse Products
  ↓
Product Detail
  ↓
Add to Cart
  ↓
Cart
  ↓
Checkout
  ↓
Enter Customer Information
  ↓
Place Order
  ↓
Order Confirmation
  ↓
My Account
  ↓
Order Details
```

---

## 📸 Screenshots

Add project screenshots here to demonstrate the user interface.

Recommended screenshots:

```text
screenshots/
│
├── home.png
├── products.png
├── product-detail.png
├── cart.png
├── checkout.png
├── order-success.png
├── account.png
├── order-detail.png
├── wishlist.png
├── login.png
└── admin-orders.png
```

Example:

```markdown
## Screenshots

### Home Page
![E-commerce Home Page](screenshots/ecommerce_homepage.png)

### Login Page
![Login Page](screenshots/login_page.png)

### Product Details
![Product Details](screenshots/product_detail.png)

### Shopping Cart
![Shopping Cart](screenshots/shopping_cart.png)

### Checkout
![Checkout Page](screenshots/checkout_page.png)

## 🔒 Security Notes

For production deployment, update the Django settings before publishing the application:

* Set `DEBUG = False`
* Configure `ALLOWED_HOSTS`
* Use environment variables for secret keys
* Configure a production database
* Configure secure static/media file serving
* Use HTTPS
* Configure secure cookies

The current configuration is intended for local development and demonstration.

---

## 🌱 Future Improvements

Possible future enhancements include:

* Online payment gateway
* Product reviews and ratings
* Advanced product filtering
* Product pagination
* Discount and coupon system
* Email order confirmation
* Shipping tracking
* Multiple product images
* Product variants such as size and color
* REST API
* Production deployment
* PostgreSQL database
* Advanced admin dashboard

---

## 🎯 Project Purpose

This project was developed as a practical Django e-commerce application to demonstrate:

* Django web development
* CRUD operations
* Database relationships
* User authentication
* Session-based shopping cart
* Order processing
* Inventory management
* Media file handling
* Django Admin customization
* Responsive frontend development

---

## 👩‍💻 Author

**Shumaila Ashraf**

BS Computer Science Graduate

---

## 📄 License

This project is created for educational, portfolio, and demonstration purposes.

```
```
