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


## Celery & RabbitMQ Setup

1. Install RabbitMQ and ensure it is running (default: amqp://guest:guest@localhost:5672//).
2. Start Celery worker (PowerShell):
	```powershell
	celery -A alx_travel_app worker --loglevel=info
	```
3. Celery will use the broker URL from your `.env` or settings.py.

## Email Notification (Booking Confirmation)

- Configure email backend settings in `.env` or `settings.py` (see EMAIL_HOST, EMAIL_PORT, etc.).
- When a booking is created, a confirmation email is sent asynchronously using Celery.

## Testing Background Task

1. Create a booking via API or admin.
2. Check Celery worker logs for email task execution.
3. Confirm the email is received at the specified address.
