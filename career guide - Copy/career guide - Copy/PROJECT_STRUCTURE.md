# Career Guider - Project Structure

## Overview
A Django-based career guidance platform with role-based access, assessments, and personalized recommendations.

## Project Structure

```
career_guider/
├── career_guider/          # Main project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py            # Root URL configuration
│   ├── wsgi.py            # WSGI config
│   └── asgi.py            # ASGI config
│
├── users/                  # User management app
│   ├── models.py          # Custom User model with roles (USER/ADMIN/EXPERT)
│   ├── views.py           # Auth views (login, register, dashboard)
│   ├── forms.py           # User forms
│   ├── urls.py            # User URLs
│   └── admin.py           # User admin configuration
│
├── tests/                  # Test/Assessment app
│   ├── models.py          # Test, Question, Result models
│   ├── views.py           # Test listing and results
│   ├── urls.py            # Test URLs
│   └── admin.py           # Test admin configuration
│
├── subscriptions/          # Subscription & payment app
│   ├── models.py          # Plan, Subscription, Payment models
│   ├── views.py           # Plan listing
│   ├── urls.py            # Subscription URLs
│   └── admin.py           # Subscription admin configuration
│
├── experts/                # Expert panel app
│   ├── models.py          # Expert model
│   ├── views.py           # Expert dashboard and results review
│   ├── urls.py            # Expert URLs
│   └── admin.py           # Expert admin configuration
│
├── recommendations/        # Career recommendations app
│   ├── models.py          # CareerRecommendation model
│   ├── views.py           # Recommendation display
│   ├── urls.py            # Recommendation URLs
│   └── admin.py           # Recommendation admin configuration
│
├── adminpanel/             # Custom admin dashboard
│   ├── views.py           # Admin dashboard with stats
│   ├── urls.py            # Admin panel URLs
│   └── templates/         # Admin dashboard template
│
├── templates/              # HTML templates
│   ├── base.html          # Base template with navbar
│   ├── home.html          # Landing page (public/logged-in views)
│   ├── users/             # User templates
│   ├── tests/             # Test templates
│   ├── subscriptions/     # Subscription templates
│   ├── experts/           # Expert templates
│   ├── recommendations/   # Recommendation templates
│   └── adminpanel/        # Admin panel template
│
├── static/                 # Static files
│   └── css/
│       └── styles.css     # Custom CSS
│
├── media/                  # User uploads (created on first upload)
├── db.sqlite3             # SQLite database
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Git ignore file
└── venv/                  # Virtual environment
```

## Key Features

### 1. User Management
- Custom User model with roles: USER, ADMIN, EXPERT
- Registration and authentication
- Role-based redirects after login
- User dashboard

### 2. Tests & Assessments
- Test creation and management
- Question bank with multiple choice options
- Result tracking and scoring
- Source tracking (Admin/Expert created)

### 3. Subscriptions
- Multiple subscription plans
- Payment tracking
- Subscription status management
- Plan duration tracking

### 4. Expert Panel
- Expert profiles
- Question review and addition
- Result analysis capabilities

### 5. Recommendations
- System-generated recommendations
- Expert-reviewed recommendations
- Confidence scoring
- Linked to test results

### 6. Admin Dashboard
- Statistics overview (users, tests, plans, experts)
- Recent activity monitoring
- Quick links to Django admin for detailed management
- Role-based access control

## URLs

### Public URLs
- `/` - Home page (public landing or logged-in dashboard)
- `/users/register/` - User registration
- `/users/login/` - User login

### Authenticated URLs
- `/users/dashboard/` - User dashboard
- `/tests/` - Test listing
- `/tests/results/` - User's test results
- `/subscriptions/` - Subscription plans
- `/recommendations/` - Career recommendations

### Role-Specific URLs
- `/adminpanel/` - Admin dashboard (ADMIN only)
- `/experts/` - Expert dashboard (EXPERT only)
- `/admin/` - Django admin interface (superuser/staff)

## Models

### User (users.User)
- username, email, password
- name, role (USER/ADMIN/EXPERT)
- date_joined

### Test (tests.Test)
- name, type
- created_by (FK to User)
- created_at

### Question (tests.Question)
- test (FK to Test)
- question_text, options (JSON)
- correct_opt, source_type, source_id

### Result (tests.Result)
- user (FK to User), test (FK to Test)
- score, analysis
- date_taken

### Plan (subscriptions.Plan)
- name, price, duration
- description

### Subscription (subscriptions.Subscription)
- user (FK to User), plan (FK to Plan)
- start_date, end_date, status

### Payment (subscriptions.Payment)
- user (FK to User), plan (FK to Plan)
- amount, txn_id, date, status

### Expert (experts.Expert)
- name, expertise_area
- hired_by (FK to User)
- contact_info

### CareerRecommendation (recommendations.CareerRecommendation)
- result (FK to Result)
- career_name, description
- generated_by_type (SYSTEM/EXPERT)
- generated_by_id, confidence_score

## Database
- Default: SQLite (db.sqlite3)
- Production-ready: PostgreSQL (configure in settings.py)

## Admin Credentials
- Username: admin
- Email: admin@example.com
- Password: Admin@12345

## Development Server
```bash
python manage.py runserver 8001
```
Access at: http://127.0.0.1:8001/

## Next Steps for Development
1. Implement test-taking flow with question forms
2. Add payment gateway integration
3. Build recommendation algorithm
4. Add expert review workflow
5. Implement email notifications
6. Add data export features
7. Create analytics dashboard
