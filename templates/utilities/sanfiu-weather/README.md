# Sanfiu Weather

![Sanfiu Weather running with sample data](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu Weather running on a phone-sized screen](preview-mobile.webp)

</details>

A weather dashboard starter with a current-conditions panel, hourly forecast strip, 10-day city pages, location search, and Django admin. Its sample forecasts are editable database records. The project does not fetch live weather data until a provider is connected.

## Included

- Python 3.10+, Django 5.2, SQLite or PostgreSQL, Django templates and CSS
- Searchable city dashboard, individual city forecasts, and account-based saved cities
- Current conditions, humidity and wind details, sample hourly and 10-day records
- Admin management for cities, hourly forecasts, and daily forecasts
- Repeatable demo cities and forecast records via `seed_demo`
- Responsive interface with English copy

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` and manage weather data at `/admin/`. For local PostgreSQL in Docker, set a local password in `.env` and run `docker compose up --build`. Then use `docker compose exec web python manage.py seed_demo` and `docker compose exec web python manage.py createsuperuser`.

## Live data

The included current, hourly, and daily values are illustrative sample content, not forecasts for the listed cities. Connect a weather provider in the view or add a scheduled import command before showing conditions to visitors. Do not present the seeded values as live weather. The included demo artwork can be replaced using the admin editor.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.

Use **Sign in** in the site header to access the visitor account and create a new account. Visitors can still browse without an account.
