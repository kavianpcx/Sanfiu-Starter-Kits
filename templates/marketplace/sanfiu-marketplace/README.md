# Sanfiu Marketplace

![Sanfiu Marketplace UI preview](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu Marketplace running on a phone-sized screen](preview-mobile.webp)

</details>

A multi-seller storefront with a seller application flow, admin review, seller-only product management, and per-item order fulfillment status. Buyers can sign in to track orders or use the guest checkout. Admin manages sellers, listings, and orders.

## Stack

- Python 3.10
- Django 5.2 LTS
- SQLite for the quickest local start, or PostgreSQL with Docker Compose
- Django templates and plain CSS

## Run locally

From this folder:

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

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` and copy the environment file with `Copy-Item .env.example .env`.

Open `http://127.0.0.1:8000/` for the marketplace and `http://127.0.0.1:8000/admin/` for seller, catalog, and order administration. The demo sellers are disabled accounts used only to attach sample products. To exercise the seller portal, apply for a shop, approve it in admin, then sign in with the account you created.

For local PostgreSQL with Docker Compose, set a local password in `.env` and run `docker compose up --build`. Create an admin user with `docker compose exec web python manage.py createsuperuser`.

## Seller flow

1. A seller applies and creates a password-protected account.
2. The account stays in review until an admin approves or rejects it.
3. Approved sellers can add or edit only their own listings.
4. New or edited listings stay unpublished until an admin activates them.
5. Sellers can see and update fulfillment for order items tied to their own products.

## Before deploying

This starter records orders and inventory but does not process payment, calculate shipping or tax, issue refunds, send email, or pay out sellers. Seller order views expose the recipient's name, phone, and delivery address only for that seller's ordered products. Configure privacy notices, data retention, payment, shipping, and payout services for your business and jurisdiction. Docker Compose is for local development, not production. For a real marketplace, use PostgreSQL, a private `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, correct allowed hosts, HTTPS static hosting, rate limits for seller signup and login, and Django's deployment checklist. Never use the sample secrets in production.

The software in this kit is MIT licensed. The included demo artwork is provided with the kit for use and replacement.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.

Use **Sign in** in the site header to access the visitor account and create a new account. Visitors can still browse without an account.
