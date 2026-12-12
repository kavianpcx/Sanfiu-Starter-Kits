# Sanfiu Academy

A customizable online learning starter with a course catalog, student accounts, enrollment, lesson pages, progress tracking, sample content, and an admin panel.

![Sanfiu Academy UI preview](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu Academy running on a phone-sized screen](preview-mobile.webp)

</details>

## Stack

- Python 3.10+
- Django 5.2 LTS
- SQLite for the quickest local start, or PostgreSQL with Docker Compose
- Django templates and plain CSS

## Included

- Searchable course catalog with categories and featured courses
- Student signup, sign-in, enrollment, and personal learning dashboard
- Ordered lesson pages with an in-page player for uploaded video and optional links to hosted lessons
- Lesson completion and per-course progress tracking
- Django admin for course content, enrollments, and progress
- Demo courses and lessons that can be safely re-seeded

## Run locally

From this folder:

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    cp .env.example .env
    python manage.py migrate
    python manage.py seed_demo
    python manage.py createsuperuser
    python manage.py runserver

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` and copy the environment file with `Copy-Item .env.example .env`.

Open `http://127.0.0.1:8000/` to browse courses, `http://127.0.0.1:8000/accounts/signup/` to create a learner account, and `http://127.0.0.1:8000/admin/` to manage content.

To use PostgreSQL in Docker, set a local password in `.env`, then run `docker compose up --build`. In another terminal, create an admin account with `docker compose exec web python manage.py createsuperuser`. Add sample courses with `docker compose exec web python manage.py seed_demo`.

## Customize

- Change course copy, instructors, levels, categories, and lessons in the admin panel.
- Update the visual system in `static/css/site.css` and shared layout in `templates/base.html`.
- Replace the bundled covers in the course editor.
- Add course-specific fields or connect your preferred video hosting service in `academy/models.py`.

## Before deploying

This starter handles free enrollment and lesson progress. Paid enrollment, private video delivery, certificates, and instructor payouts require extra integrations. Local video uploads are public files. Access rules apply to lesson pages. Docker Compose is for local development. Before deployment, use PostgreSQL, configure a private `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=0` and `DJANGO_ALLOWED_HOSTS`, serve static files over HTTPS, configure backups and email, and review Django's deployment checklist. Never use the sample values in production.

The software in this kit is MIT licensed. The included demo artwork is provided with the kit for use and replacement.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.
