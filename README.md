# Applicant Tracking System (ATS)

A professional Django-based Applicant Tracking System designed for recruiters to efficiently manage and sort through hundreds of job applications.

## 🎯 Project Overview

This ATS is built with Django and provides a clean, intuitive interface for recruiters to:
- Accept job applications from candidates
- View and manage applicant information
- Filter and search through applications
- Track applicant status through the hiring pipeline
- Download and review resumes

## 🚀 Features

### Core Functionality
- **Public Application Form**: Candidates can submit applications with resume uploads
- **Recruiter Dashboard**: Comprehensive view of all applicants with real-time statistics
- **Advanced Filtering**: Filter by status, role, experience level, and search by name/skills/email
- **Applicant Management**: Detailed applicant profiles with status tracking
- **Resume Management**: PDF resume upload and download functionality
- **Status Pipeline**: Track applicants through stages (New → Reviewed → Shortlisted → Interview → Rejected)

### User Experience
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Professional UI**: Modern, clean interface with enterprise-grade design
- **Real-time Statistics**: Dashboard metrics showing applicant counts by status
- **Intuitive Navigation**: Easy-to-use interface with clear visual hierarchy
- **Accessibility**: WCAG-compliant design with proper ARIA labels and keyboard navigation

## 🛠️ Technology Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (development), Mysql (production)
- **Frontend**: Bootstrap 5.3.2, Bootstrap Icons
- **Styling**: Custom CSS with professional color palette

## 📋 Requirements

- Python 3.9+
- Django 4.2+
- pip

## 🔧 Installation & Setup

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ats-django
   ```

2. **Create virtual environment**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # Linux/Mac
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Application Form: http://127.0.0.1:8000/

## 📁 Project Structure

```
ats-django/
├── applications/          # Main Django app
│   ├── migrations/        # Database migrations
│   ├── static/            # CSS and static files
│   ├── templates/         # HTML templates
│   ├── admin.py          # Django admin configuration
│   ├── forms.py          # Form definitions
│   ├── models.py         # Database models
│   ├── urls.py           # URL routing
│   ├── views.py          # View logic
│   └── serializers.py    # DRF serializers (for future API)
├── ats_project/          # Django project settings
│   ├── settings.py       # Project configuration
│   ├── urls.py           # Root URL configuration
│   └── wsgi.py           # WSGI configuration
├── media/                 # User-uploaded files (resumes)
├── staticfiles/           # Collected static files (production)
├── manage.py              # Django management script
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

Done