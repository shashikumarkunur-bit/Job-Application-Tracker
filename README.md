# Applywise — Job Application Tracker

A small Django app for keeping your job search organized. Each account has a private dashboard and application list.

## Features

- Create an account and log in
- Track company, role, location, application date, status, job link, salary, and notes
- Search by company or role and filter by status
- View a dashboard with pipeline counts and recent applications
- Edit and delete your own applications

## Run locally

From the project folder in PowerShell:

```powershell
.\env\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ and create an account.

Install dependencies in the existing environment with `python -m pip install -r requirements.txt`.

## Configuration

The local defaults use SQLite and enable Django debug mode. Before deploying, set a unique `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=False`, and set `DJANGO_ALLOWED_HOSTS` to your hostnames (comma-separated). Use a production-ready database and HTTPS configuration for a public deployment.
