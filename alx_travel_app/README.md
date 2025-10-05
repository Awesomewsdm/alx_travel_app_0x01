# ALX Travel App

Minimal Django project scaffold for ALX Travel with DRF, CORS, Celery, MySQL, and Swagger (drf-yasg).

Setup
1. Create a virtualenv: python -m venv venv
2. Activate it (PowerShell): .\\venv\\Scripts\\Activate.ps1
3. Install dependencies: pip install -r requirements.txt
4. Copy `.env.example` to `.env` and fill values.
5. Run migrations: python manage.py migrate
6. Create a superuser: python manage.py createsuperuser
7. Runserver: python manage.py runserver

Swagger: http://127.0.0.1:8000/swagger/
