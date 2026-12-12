# Sanfiu Market

A customizable full-stack starter for a small online store. It includes a responsive storefront, product catalog, session-based shopping bag, order placement, inventory tracking, sample catalog data, and Django's password-protected admin panel.

![Sanfiu Market UI preview](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu Market running on a phone-sized screen](preview-mobile.webp)

</details>

## Stack

- Python 3.10+
- Django 5.2 LTS
- SQLite for the quickest local start, or PostgreSQL with Docker Compose
- Django templates and plain CSS

## Included

- Product search and category filters
- Product detail pages and responsive storefront
- Shopping bag stored in the visitor's session
- Server-validated checkout that records an order and reduces stock
- Admin pages for products, categories, and order status
- Customer signup, sign-in, account order history, and guest checkout
- Six sample products with editable names, prices, copy, and image URLs
- Local migrations and a repeatable demo-data command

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

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`. Copy `.env.example` to `.env` in PowerShell with `Copy-Item .env.example .env`.

Open `http://127.0.0.1:8000/` for the store, `/accounts/signup/` to create a customer account, `/account/` for order history, and `http://127.0.0.1:8000/admin/` for product and order management. Customer orders placed while signed in appear in the account; guest checkout remains available. The admin username and password are the ones you create with `createsuperuser`.

## Run with PostgreSQL

After copying `.env.example` to `.env`, change `POSTGRES_PASSWORD` and start the included local containers:

```bash
docker compose up --build
```

The compose setup waits for PostgreSQL, applies migrations, and loads the sample products. In another terminal, create an admin account with `docker compose exec web python manage.py createsuperuser`. Then open `http://127.0.0.1:8000/`.

## Customize

- Change the store name and page copy in `templates/`.
- Adjust colors, spacing, and typography in `static/css/site.css`.
- Manage product names, descriptions, prices, stock, and images in the admin panel.
- Update the starter catalog in `catalog/management/commands/seed_demo.py` and run `python manage.py seed_demo` again.



## Before deploying

This starter records orders but does not charge customers, send email, or calculate shipping or taxes. Customer accounts use Django's built-in session authentication. Add a payment service, email delivery, and region-specific shipping and tax rules for your use case. The included Docker Compose file is for local development, not production. For a real store, use a managed PostgreSQL service, set a private `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=0`, configure `DJANGO_ALLOWED_HOSTS`, serve static files over HTTPS, and review Django's deployment checklist. Never reuse the demo secret or local database password in production.

The software in this kit is MIT licensed. The included demo artwork is provided with the kit for use and replacement.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.
