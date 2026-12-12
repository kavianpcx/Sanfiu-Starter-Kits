# Sanfiu Devices

![Sanfiu Devices UI preview](preview.webp)

<details>
<summary>Mobile screenshot</summary>

![Sanfiu Devices running on a phone-sized screen](preview-mobile.webp)

</details>

An original device showcase starter with product storytelling, spec pages, and an inquiry workflow. The layout takes cues from clean product-launch sites while using its own brand, text, and assets.

## Included

- Django catalog with categories, featured devices, prices, descriptions, and specifications
- Responsive collection and product detail pages
- Inquiry form, signed-in visitor history, and inquiry triage in Django admin
- SQLite quick start or PostgreSQL through Docker Compose
- Sample phones and computers added with seed_demo

## Run locally

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    cp .env.example .env
    python manage.py migrate
    python manage.py seed_demo
    python manage.py createsuperuser
    python manage.py runserver

Browse at http://127.0.0.1:8000/ and manage products and inquiries at /admin/. For PostgreSQL in Docker, set a local password in .env and run docker compose up --build. Seed the catalog with docker compose exec web python manage.py seed_demo and create the admin user with docker compose exec web python manage.py createsuperuser.

This is a product showcase, not a checkout system. Add a payment provider and stock workflow if customers need to buy online. Replace the bundled demo images in the admin editor.

The software in this kit is MIT licensed. The included demo artwork is provided with the kit for use and replacement.

## Site settings and media

In Django admin, open **Website settings** and add a record. Set the site name, homepage headline and description, contact email, logo, cover photo, and optional MP4 or WebM. Set a text alternative when adding video. The app ships with local demo artwork. Where the content has an image field, upload an image in its admin editor or use an image URL.

Uploaded files are served locally by the development server. On a deployment, configure public media storage and a media URL separately from the application origin. Password resets are printed to the terminal in development. For deployment, set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, and `DEFAULT_FROM_EMAIL` to your mail provider's settings.

Use **Sign in** in the site header to access the visitor account and create a new account. Visitors can still browse without an account.
