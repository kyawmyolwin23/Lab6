# DTI412 Lab 05 & Lab 06 — Complete Standalone Django + DRF Project

This archive contains a complete, runnable standalone Django project combining **Lab 05** (Internship Management System structure with `accounts` and `internships` apps, views/templates/forms/admin) and **Lab 06** (RESTful API with Django REST Framework: `InternshipRequestSerializer`, `views_apiview.py`, Generic Views `ListCreateAPIView` & `RetrieveUpdateDestroyAPIView`, and `/api/v1/internships/` endpoints).

## Quick Start (VS Code Terminal)

1. Create and activate a virtual environment:
   - Windows:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - macOS / Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

3. Run migrations and create a superuser (for testing API/admin):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Start the development server:
   ```bash
   python manage.py runserver
   ```

## Endpoints to Test
- Browsable API: `http://127.0.0.1:8000/api/v1/internships/`
- Detail API: `http://127.0.0.1:8000/api/v1/internships/1/`
- DRF Auth Login: `http://127.0.0.1:8000/api-auth/login/`
- Admin: `http://127.0.0.1:8000/admin/`
- Internship Web Views: `http://127.0.0.1:8000/internships/`
