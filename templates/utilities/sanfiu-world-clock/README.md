# Sanfiu World Clock

![Sanfiu World Clock UI preview](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu World Clock running on a phone-sized screen](preview-mobile.webp)

</details>

A full-stack world-clock starter with an admin-managed city list, live local clocks, and a browser-side time-zone converter. All interface copy is in English.

## Included

- Django model for locations and valid IANA time-zone names
- Live clocks and dates that tick in the browser using Intl.DateTimeFormat
- Time-zone conversion across the available cities and account-based favorites
- Django admin and sample cities
- SQLite quick start or PostgreSQL through Docker Compose

## Run locally

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    cp .env.example .env
    python manage.py migrate
    python manage.py seed_demo
    python manage.py createsuperuser
    python manage.py runserver

Open http://127.0.0.1:8000/ and manage locations at /admin/. For PostgreSQL in Docker, set a local password in .env and run docker compose up --build, then run docker compose exec web python manage.py seed_demo and docker compose exec web python manage.py createsuperuser.

The site uses the browser's time-zone database for display and conversion. Add the locations your audience needs in admin. The clock tools run without any external imagery.

The software in this kit is MIT licensed. The included demo artwork is provided with the kit for use and replacement.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.

Use **Sign in** in the site header to access the visitor account and create a new account. Visitors can still browse without an account.
