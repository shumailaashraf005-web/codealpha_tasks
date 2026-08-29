🌐 SocialHub — Social Media Platform

A modern and responsive Social Media Platform built with Django, HTML, CSS, and JavaScript.

SocialHub allows users to create profiles, share posts, interact through likes and comments, follow other users, search for users, and receive notifications — providing the core features of a real-world social networking application.
---

## 📌 Project Overview

**SocialHub** is a social media platform where registered users can:

* Create and manage their profile
* Upload a profile picture
* Create posts
* Edit and delete their own posts
* Like and unlike posts
* Add and delete comments
* Follow and unfollow other users
* Search for users
* View other users' profiles
* Receive notifications
* View their notifications
* Navigate through posts using pagination

The application provides a simple and clean social-media-style interface while focusing on practical Django functionality.

---

## ✨ Features

### 🔐 User Authentication

* User registration
* User login
* User logout
* Login-protected pages
* User-specific profile and content access

### 👤 User Profiles

Each user has a profile containing:

* Username
* Profile picture
* Bio
* User posts
* Follow information

Users can visit their own profile as well as other users' profiles.

### 📝 Posts

Authenticated users can:

* Create posts
* View posts in the home feed
* Edit their own posts
* Delete their own posts
* View post creation date and time

Only the author of a post can edit or delete it.

### ❤️ Likes

Users can:

* Like posts
* Unlike posts
* See the total number of likes
* See whether they have already liked a post

### 💬 Comments

Users can:

* Add comments to posts
* View comments
* Delete their own comments
* See comment author and creation time

### 👥 Follow / Unfollow

Users can:

* Follow other users
* Unfollow users
* View profiles of other users
* Build connections with other SocialHub users

### 🔔 Notifications

The application provides notifications for user interactions such as:

* New followers
* Other relevant user activity

Unread notifications are displayed with a notification indicator, and users can open the notifications page to view them.

### 🔎 User Search

Users can search for other users by username.

The search page provides:

* Search input
* Matching users
* Profile pictures
* User bios
* View Profile buttons
* Empty search results handling

### 📄 Pagination

The home feed uses pagination to prevent all posts from being displayed on a single page.

Users can navigate using:

* Previous
* Page numbers
* Next

---

## 🛠️ Technologies Used

### Backend

* **Python**
* **Django**
* **SQLite**

### Frontend

* **HTML5**
* **CSS3**
* **JavaScript**

### Other

* Django Templates
* Django Authentication
* Django ORM
* Django Messages Framework
* Image/File Uploads
* Git & GitHub

---

## 📁 Project Structure

```text
social-media-platform/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── social/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   └── ...
│
├── media/
│   └── profile_pictures/
│
├── .gitignore
├── db.sqlite3
├── manage.py
└── requirements.txt
```

> `.venv/` is used for local development and should not be uploaded to GitHub.

---

## ⚙️ Installation & Setup

Follow these steps to run SocialHub locally.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/social-media-platform.git
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Open the project directory

```bash
cd social-media-platform
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

#### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create an admin user

```bash
python manage.py createsuperuser
```

Follow the instructions in the terminal.

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

---

## 🗄️ Database

The project currently uses **SQLite**, which is Django's default lightweight database.

The database stores application data such as:

* Users
* Profiles
* Posts
* Comments
* Likes
* Follows
* Notifications

For a production deployment, the project can be migrated to a database such as PostgreSQL.

---

## 🔒 Security & Access Control

SocialHub uses Django's built-in authentication system.

The application also applies ownership checks so users cannot directly modify content belonging to another user.

For example:

* Users can edit their own posts.
* Users can delete their own posts.
* Users can delete their own comments.
* Authentication-protected pages require login.

---

## 🧪 Testing the Application

After starting the development server, the main functionality can be tested by creating two or more user accounts.

### Suggested test flow

1. Register User A.
2. Register User B.
3. Update profile information.
4. Create a post.
5. Like the post.
6. Add a comment.
7. Follow another user.
8. Search for users.
9. Visit another user's profile.
10. Check notifications.
11. Edit a post.
12. Delete a post.
13. Delete a comment.
14. Test pagination with multiple posts.

You can also run Django's system checks:

```bash
python manage.py check
```

Expected result:

```text
System check identified no issues (0 silenced).
```

---

## 📱 User Interface

The application includes:

* Navigation bar
* User profile area
* Home feed
* Post cards
* Like and comment sections
* Search interface
* Notifications
* Profile pages
* Create/Edit Post pages
* Responsive layout

The frontend is built using standard HTML, CSS and JavaScript without depending on a large frontend framework.

---

## 🚀 Future Improvements

Possible future improvements include:

* Direct messaging
* Real-time notifications
* Image posts
* Multiple media uploads
* Post sharing
* Reply-to-comment functionality
* User recommendations
* Hashtags
* Advanced search filters
* Dark mode
* REST API
* PostgreSQL database
* Production deployment
* Automated tests
* Improved mobile UI

---

## 📸 Screenshots

### 🏠 Home Feed
![Home Feed](screenshots/SocialHub_Home.png)

### 👤 User Profile
![Profile](screenshots/SocialHub_Profile.png)

### 🔎 Search Users
![Search Users](screenshots/SocialHub_Search.png)

### 🔐 Login
![Login](screenshots/SocialHub_Login.png)

### ✍️ Create Post
![Create Post](screenshots/SocialHub_Create_Post.png)

## 🎯 Learning Goals

This project was created as a practical Django project to strengthen understanding of:

* Django project structure
* Django models
* Database relationships
* Django views
* URL routing
* Templates
* Authentication
* CRUD operations
* File uploads
* User permissions
* QuerySets
* Pagination
* Notifications
* Frontend integration
* Git and GitHub workflow

---

## 📌 Project Status

**Status: Completed**

The core SocialHub functionality has been implemented and tested, including authentication, profiles, posts, comments, likes, follow/unfollow, notifications, user search, and pagination.

---

## 👩‍💻 Author

**Shumaila Ashraf**

BS Computer Science

This project was developed as a practical portfolio project using Django and Python.

---

## 📄 License

This project is available for learning and portfolio purposes.
