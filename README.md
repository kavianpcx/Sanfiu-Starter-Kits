# Sanfiu Starter Kits

Eight free, standalone website kits built with Python and Django. Every ZIP contains the frontend, backend, migrations, sample data, public accounts, Django admin, and a setup guide. The software is [MIT licensed](LICENSE).

## Choose a kit

Each kit has a distinct homepage built around its primary task: browse a shop, book an event, start a lesson, compare a device, or look up a place. The redesign uses a tighter alignment grid, clear action hierarchy, keyboard focus, and lightweight, optional motion rather than a shared effect on every kit.

The previews below were captured from the running, seeded kits. Open any image for the full desktop view, or choose its mobile preview. Each ZIP contains the same source shown here.

| | |
| --- | --- |
| [![Market running on desktop](templates/ecommerce/sanfiu-market/preview.webp)](templates/ecommerce/sanfiu-market/preview.webp)<br>**Market** · Online store<br>Product search, shopping bag, guest checkout, customer accounts, order history, inventory, and admin.<br>[Download ZIP](downloads/sanfiu-market.zip?raw=true) · [Mobile preview](templates/ecommerce/sanfiu-market/preview-mobile.webp) · [Source & setup](templates/ecommerce/sanfiu-market) | [![Live running on desktop](templates/events/sanfiu-live/preview.webp)](templates/events/sanfiu-live/preview.webp)<br>**Live** · Event discovery<br>Event listings, capacity-limited reservations, guest booking, attendee history, and admin.<br>[Download ZIP](downloads/sanfiu-live.zip?raw=true) · [Mobile preview](templates/events/sanfiu-live/preview-mobile.webp) · [Source & setup](templates/events/sanfiu-live) |
| [![Marketplace running on desktop](templates/marketplace/sanfiu-marketplace/preview.webp)](templates/marketplace/sanfiu-marketplace/preview.webp)<br>**Marketplace** · Multi-vendor store<br>Independent shops, buyer accounts, seller applications, listing review, checkout, and fulfillment.<br>[Download ZIP](downloads/sanfiu-marketplace.zip?raw=true) · [Mobile preview](templates/marketplace/sanfiu-marketplace/preview-mobile.webp) · [Source & setup](templates/marketplace/sanfiu-marketplace) | [![Academy running on desktop](templates/education/sanfiu-academy/preview.webp)](templates/education/sanfiu-academy/preview.webp)<br>**Academy** · Online courses<br>Learner signup, course enrollment, video lessons, progress tracking, and admin.<br>[Download ZIP](downloads/sanfiu-academy.zip?raw=true) · [Mobile preview](templates/education/sanfiu-academy/preview-mobile.webp) · [Source & setup](templates/education/sanfiu-academy) |
| [![Tickets running on desktop](templates/ticketing/sanfiu-tickets/preview.webp)](templates/ticketing/sanfiu-tickets/preview.webp)<br>**Tickets** · Cinema and attraction reservations<br>Screenings and attractions, buyer accounts, seller offers, booking history, and inventory.<br>[Download ZIP](downloads/sanfiu-tickets.zip?raw=true) · [Mobile preview](templates/ticketing/sanfiu-tickets/preview-mobile.webp) · [Source & setup](templates/ticketing/sanfiu-tickets) | [![Devices running on desktop](templates/showcase/sanfiu-devices/preview.webp)](templates/showcase/sanfiu-devices/preview.webp)<br>**Devices** · Product showcase<br>Device and specification pages, inquiry form, visitor inquiry history, and admin.<br>[Download ZIP](downloads/sanfiu-devices.zip?raw=true) · [Mobile preview](templates/showcase/sanfiu-devices/preview-mobile.webp) · [Source & setup](templates/showcase/sanfiu-devices) |
| [![Weather running on desktop](templates/utilities/sanfiu-weather/preview.webp)](templates/utilities/sanfiu-weather/preview.webp)<br>**Weather** · Weather dashboard<br>Search by city, hourly and 10-day sample forecasts, saved cities, and admin.<br>[Download ZIP](downloads/sanfiu-weather.zip?raw=true) · [Mobile preview](templates/utilities/sanfiu-weather/preview-mobile.webp) · [Source & setup](templates/utilities/sanfiu-weather) | [![World Clock running on desktop](templates/utilities/sanfiu-world-clock/preview.webp)](templates/utilities/sanfiu-world-clock/preview.webp)<br>**World Clock** · Time-zone tools<br>Live clocks, time-zone conversion, city search, saved cities, and admin.<br>[Download ZIP](downloads/sanfiu-world-clock.zip?raw=true) · [Mobile preview](templates/utilities/sanfiu-world-clock/preview-mobile.webp) · [Source & setup](templates/utilities/sanfiu-world-clock) |

## Run a kit locally

Download and extract one ZIP. From the extracted kit folder, run:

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

On Windows PowerShell, use `.venv\Scripts\Activate.ps1` and `Copy-Item .env.example .env`. Open [the website](http://127.0.0.1:8000/) or [Django admin](http://127.0.0.1:8000/admin/). The admin account is the one you create above. Visitors can create their own accounts through the site's sign-in page.

## Make it yours

- In **Website settings** in admin, set the name, homepage headline, description, contact email, logo, cover, and optional welcome video.
- Replace the sample catalog, events, courses, or locations in your kit's admin. Catalog items with image fields accept a local upload or an external URL. Academy also includes a sample lesson video and an upload field for replacement videos.
- For an existing installation, back up the database and media, then install the updated requirements and run the new migrations. Seed commands are intended for demo databases.
- For deployment, configure your own database, media hosting, and email delivery. Password reset emails are printed to the terminal in local development.
- Store and marketplace checkout record orders. Live and Tickets record unpaid reservations. Real payments, ticket scanning, and live weather data require provider integrations.

[Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md) · [Release archive](https://github.com/kavianpcx/Sanfiu-Starter-Kits/releases)
