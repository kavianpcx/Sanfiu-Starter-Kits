# Sanfiu Tickets

![Sanfiu Tickets running with sample data](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu Tickets running on a phone-sized screen](preview-mobile.webp)

</details>

A cinema and attraction ticket-marketplace starter with movie discovery, dated screenings, venue details, seller offers, quantity-limited reservations, seller approval, and Django admin. The demo seed includes fictional film sessions and water-park day passes.

## Stack and features

- Python 3.10+, Django 5.2, SQLite or PostgreSQL, Django templates and CSS
- Search and category filters for movies, water parks, attractions, and other tickets
- Screening and venue detail pages with seller offers and available quantities
- Seller signup, admin approval, listing review, and seller dashboard
- Buyer signup, a separate buyer sign-in, prefilled booking details, and a reservation history for bookings made while signed in
- A reservation flow that checks and decrements available inventory
- Repeatable sample sessions and ticket offers via `seed_demo`

## Run locally

From this folder, run:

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

Open `http://127.0.0.1:8000/` to browse sample tickets, `/accounts/buyer-signup/` to create a ticket-holder account, `/sell/apply/` to create a seller account, and `/admin/` to manage shows and approvals. Sign in before a reservation to save it to `/account/tickets/`; guest checkout remains available. New sellers need admin approval before their offers can be published.

For local PostgreSQL, change the password in `.env`, then run `docker compose up --build`. Use `docker compose exec web python manage.py seed_demo` and `docker compose exec web python manage.py createsuperuser` to load demo records and make an admin.

## Before deployment

The reservation flow updates sample inventory but is not a paid booking system. It does not charge buyers, issue or transfer scannable tickets, assign specific cinema seats, verify seller identity, send email, or handle refunds and disputes. Guest reservations cannot be attached to an account later. Add a payment provider, real seat or capacity inventory, seller verification, and ticket validation before production. All show and water-park records are fictional samples. Demo artwork is bundled locally.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.
