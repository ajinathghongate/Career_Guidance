# Career Guider - Django Career Guidance Platform

A comprehensive career guidance platform built with Django 4.2+ and Python 3.10+.

## Features

- **User Management**: Registration, login, and role-based access (USER/ADMIN/EXPERT)
- **Career Tests**: Multiple test types with questions and scoring
- **Subscriptions**: Plan management and payment tracking
- **Expert Panel**: Experts can review results and add questions
- **Admin Dashboard**: Comprehensive admin panel for managing all aspects
- **Career Recommendations**: AI-powered and expert-reviewed career suggestions

## Project Structure

```
career_guider/
├── career_guider/          # Main project settings
├── users/                  # User management app
├── tests/                  # Test creation and management
├── subscriptions/          # Subscription and payment handling
├── experts/                # Expert panel functionality
├── adminpanel/             # Custom admin dashboard
├── recommendations/        # Career recommendations
├── templates/              # HTML templates
├── static/                 # CSS, JS, images
└── media/                  # User uploads
```

## Installation & Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Database

Edit `career_guider/settings.py` to configure your PostgreSQL database or use SQLite for development:

```python
# For SQLite (default):
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# For PostgreSQL:
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': 'career_guider_db',
#         'USER': 'your_db_user',
#         'PASSWORD': 'your_db_password',
#         'HOST': 'localhost',
#         'PORT': '5432',
#     }
# }
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## Default URLs

- **Home**: http://127.0.0.1:8000/
- **Login**: http://127.0.0.1:8000/users/login/
- **Register**: http://127.0.0.1:8000/users/register/
- **User Dashboard**: http://127.0.0.1:8000/users/dashboard/
- **Tests**: http://127.0.0.1:8000/tests/
- **Subscriptions**: http://127.0.0.1:8000/subscriptions/
- **Admin Panel**: http://127.0.0.1:8000/adminpanel/
- **Expert Panel**: http://127.0.0.1:8000/experts/
- **Django Admin**: http://127.0.0.1:8000/admin/

## User Roles

1. **USER**: Can take tests, view results, and get recommendations
2. **ADMIN**: Full access to manage users, tests, plans, and experts
3. **EXPERT**: Can review results and add/approve questions

## Apps Overview

### users
- User registration and authentication
- User dashboard
- Profile management

### tests
- Test creation and management
- Question bank
- Test taking interface
- Result generation

### subscriptions
- Subscription plans
- Payment processing
- Subscription status tracking

### experts
- Expert management
- Question review and addition
- Result analysis

### adminpanel
- Custom admin dashboard
- User management
- Test and question management
- Plan management
- Expert management

### recommendations
- Career recommendation engine
- System-generated recommendations
- Expert-reviewed recommendations

## Technologies Used

- **Backend**: Django 4.2.7
- **REST API**: Django REST Framework 3.14.0
- **Database**: PostgreSQL (psycopg2-binary) / SQLite
- **Image Processing**: Pillow 10.1.0
- **Forms**: django-crispy-forms with Bootstrap 4
- **Frontend**: HTML5, CSS3, Bootstrap 5

## License

MIT License
