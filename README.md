<<<<<<< HEAD
# credit_approval_system
=======
# Credit Approval System (Django + DRF) - Ready to run with Docker Compose

## What this contains
- Django 4.2 project using Django REST Framework
- A `credit` app with models: `Applicant` and `CreditApplication`
- Dockerized services: `web` (Django) and `db` (Postgres)
- `docker-compose.yml` to run everything with a single command: `docker compose up --build`
- Environment variables are used for DB credentials in `docker-compose.yml`

## Quick start
1. Ensure Docker and Docker Compose are installed.
2. From repository root run:
   ```bash
   docker compose up --build
   ```
3. The API will be available at `http://localhost:8000/api/`

## Endpoints (examples)
- `GET /api/applicants/` - list applicants
- `POST /api/applicants/` - create applicant
- `GET /api/applications/` - list credit applications
- `POST /api/applications/` - create credit application

## Notes
- Run `python manage.py migrate` will be run automatically inside the container at startup.
- For production readiness, change DEBUG and add proper SECRET_KEY handling.


## New features added
- JWT authentication support (use `djangorestframework-simplejwt`). Obtain tokens at `/api/token/` and `/api/token/refresh/`.
- Docker Compose can create a Django superuser from environment variables DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL, DJANGO_SUPERUSER_PASSWORD.
- Management command `python manage.py seed` to seed sample applicant and application.
- Updated entrypoint runs migrations at container start.

## How to run (updated)
1. Build and start services:
   ```bash
   docker compose up --build
   ```
2. To seed sample data (if not seeded automatically), run inside the web container:
   ```bash
   docker compose exec web python manage.py seed
   ```
3. To obtain JWT token (after creating a user), use:
   ```bash
   curl -X POST http://localhost:8000/api/token/ -H 'Content-Type: application/json' -d '{"username":"admin","password":"adminpass"}'
   ```
>>>>>>> 24afb08 (Initial commit)
