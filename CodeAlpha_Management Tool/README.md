# Management Tool

A professional **Django-based Project Management System** designed to help teams create projects, manage tasks, collaborate with members, track task progress, and receive notifications from a centralized dashboard.

## 🚀 Features

### 🔐 Authentication

* User registration
* User login and logout
* Secure password authentication
* Change password functionality

### 📊 Dashboard

* Project overview
* Total projects count
* Total tasks count
* Completed tasks count
* Pending tasks count
* Project members count
* Unread notifications count
* Quick access to projects and tasks

### 📁 Project Management

* Create projects
* View all accessible projects
* Project detail page
* Project owner management
* Add project members
* Remove project members
* Project description and creation information

### ✅ Task Management

* Create tasks
* Assign tasks to project members
* Set task priority
* Set due dates
* Update task status
* Edit tasks
* Delete tasks
* View assigned tasks through **My Tasks**

### 📌 Task Status

Tasks can be tracked using three statuses:

* **To Do**
* **In Progress**
* **Done**

### 💬 Collaboration

* Add comments to tasks
* View task comments
* Delete your own comments
* Task-based team collaboration

### 🔔 Notifications

Users receive notifications for important project activities, including:

* Being added to a project
* Being assigned a task
* Comments on assigned tasks

### 👤 Profile Management

* View user profile
* Edit profile information
* Update bio
* Upload profile picture
* View other users' profiles

### ⚙️ Settings

* View account information
* View registered email
* Change password
* Access profile from settings

---

## 🛠️ Technologies Used

* **Python**
* **Django**
* **SQLite**
* **HTML5**
* **CSS3**
* **Django Templates**
* **Git & GitHub**

---

## 📂 Project Structure

```text
Management Tool/
│
├── manage.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── projects/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   └── migrations/
│
├── templates/
│   ├── dashboard.html
│   ├── projects.html
│   ├── my_tasks.html
│   ├── notifications.html
│   ├── edit_profile.html
│   │
│   ├── projects/
│   │   ├── project_detail.html
│   │   ├── create_project.html
│   │   ├── create_task.html
│   │   ├── edit_task.html
│   │   ├── profile.html
│   │   ├── settings.html
│   │   └── change_password.html
│   │
│   └── registration/
│       ├── login.html
│       └── register.html
│
├── static/
│   └── css/
│       └── style.css
│
├── media/
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Management-Tool
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create an admin user

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

---

## 🧪 Project Verification

The project has been checked using Django's built-in checks:

```bash
python manage.py check
```

Result:

```text
System check identified no issues.
```

Migration consistency was also verified:

```bash
python manage.py makemigrations --check
```

Result:

```text
No changes detected

```
## 🖥️ Screenshots

### 📊 Dashboard

![Dashboard](screenshots/dashboard.png)

### Login Page

![Login Page](screenshots/login.png)


### Project Detail

![Project Detail](screenshots/project-detail.png)

### Task Management

![Create Task](screenshots/create-project.png)

### My Tasks

![My Tasks](screenshots/my-tasks.png)

### Notifications

![Notifications](screenshots/notifications.png)

---

## 🔒 Security & Git

The repository excludes local and sensitive development files such as:

```text
.venv/
__pycache__/
*.pyc
db.sqlite3
media/
.env
.vscode/
```

These files should not be committed to the public GitHub repository.

---

## 🎯 Purpose

The purpose of this project is to provide a practical project-management solution where users can:

1. Create and manage projects.
2. Add team members.
3. Create and assign tasks.
4. Track task progress.
5. Collaborate through comments.
6. Receive project notifications.
7. Manage their profiles and account settings.

---

## 📌 Project Status

**Status: Completed Core Development**

The core project-management functionality has been implemented and the Django project passes the system and migration checks.

---

## 👩‍💻 Author

**Shumaila**

Built as a Django project for learning, portfolio development, and practical project-management experience.
