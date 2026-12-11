# Sanfiu Starter Kits

Eleven free, standalone website kits built with Python and Django. Every ZIP contains the frontend, backend, migrations, sample data, public accounts, Django admin, and a setup guide. **Sanfiu Starter Kits is open source under the [MIT License](LICENSE).** You can use, modify, and redistribute the code, including commercially, as long as you keep the required copyright and license notices.

[Browse the 11 kits](#choose-a-kit) · [Run locally](#run-a-kit-locally) · [راهنمای فارسی](#راهنمای-سریع-فارسی)

## Choose a kit

The images below are screenshots of the kits running with their sample data. Open a desktop or mobile preview, or download a standalone ZIP.

| | |
| --- | --- |
| [![Market running on desktop](templates/ecommerce/sanfiu-market/preview.webp)](templates/ecommerce/sanfiu-market/preview.webp)<br>**Market** · Online store<br>Product search, shopping bag, guest checkout, customer accounts, order history, inventory, and admin.<br>[Download ZIP](downloads/sanfiu-market.zip?raw=true) · [Mobile preview](templates/ecommerce/sanfiu-market/preview-mobile.webp) · [Source & setup](templates/ecommerce/sanfiu-market) | [![Live running on desktop](templates/events/sanfiu-live/preview.webp)](templates/events/sanfiu-live/preview.webp)<br>**Live** · Event discovery<br>Event listings, capacity-limited reservations, guest booking, attendee history, and admin.<br>[Download ZIP](downloads/sanfiu-live.zip?raw=true) · [Mobile preview](templates/events/sanfiu-live/preview-mobile.webp) · [Source & setup](templates/events/sanfiu-live) |
| [![Marketplace running on desktop](templates/marketplace/sanfiu-marketplace/preview.webp)](templates/marketplace/sanfiu-marketplace/preview.webp)<br>**Marketplace** · Multi-vendor store<br>Independent shops, buyer accounts, seller applications, listing review, checkout, and fulfillment.<br>[Download ZIP](downloads/sanfiu-marketplace.zip?raw=true) · [Mobile preview](templates/marketplace/sanfiu-marketplace/preview-mobile.webp) · [Source & setup](templates/marketplace/sanfiu-marketplace) | [![Academy running on desktop](templates/education/sanfiu-academy/preview.webp)](templates/education/sanfiu-academy/preview.webp)<br>**Academy** · Online courses<br>Learner signup, course enrollment, video lessons, progress tracking, and admin.<br>[Download ZIP](downloads/sanfiu-academy.zip?raw=true) · [Mobile preview](templates/education/sanfiu-academy/preview-mobile.webp) · [Source & setup](templates/education/sanfiu-academy) |
| [![Tickets running on desktop](templates/ticketing/sanfiu-tickets/preview.webp)](templates/ticketing/sanfiu-tickets/preview.webp)<br>**Tickets** · Cinema and attraction reservations<br>Screenings and attractions, buyer accounts, seller offers, booking history, and inventory.<br>[Download ZIP](downloads/sanfiu-tickets.zip?raw=true) · [Mobile preview](templates/ticketing/sanfiu-tickets/preview-mobile.webp) · [Source & setup](templates/ticketing/sanfiu-tickets) | [![Devices running on desktop](templates/showcase/sanfiu-devices/preview.webp)](templates/showcase/sanfiu-devices/preview.webp)<br>**Devices** · Product showcase<br>Device and specification pages, inquiry form, visitor inquiry history, and admin.<br>[Download ZIP](downloads/sanfiu-devices.zip?raw=true) · [Mobile preview](templates/showcase/sanfiu-devices/preview-mobile.webp) · [Source & setup](templates/showcase/sanfiu-devices) |
| [![Weather running on desktop](templates/utilities/sanfiu-weather/preview.webp)](templates/utilities/sanfiu-weather/preview.webp)<br>**Weather** · Weather dashboard<br>Search by city, hourly and 10-day sample forecasts, saved cities, and admin.<br>[Download ZIP](downloads/sanfiu-weather.zip?raw=true) · [Mobile preview](templates/utilities/sanfiu-weather/preview-mobile.webp) · [Source & setup](templates/utilities/sanfiu-weather) | [![World Clock running on desktop](templates/utilities/sanfiu-world-clock/preview.webp)](templates/utilities/sanfiu-world-clock/preview.webp)<br>**World Clock** · Time-zone tools<br>Live clocks, time-zone conversion, city search, saved cities, and admin.<br>[Download ZIP](downloads/sanfiu-world-clock.zip?raw=true) · [Mobile preview](templates/utilities/sanfiu-world-clock/preview-mobile.webp) · [Source & setup](templates/utilities/sanfiu-world-clock) |


### New: Formline, Relay, and Fieldnotes

| | |
| --- | --- |
| [![Studio running on desktop](templates/portfolio/sanfiu-studio/preview.webp)](templates/portfolio/sanfiu-studio/preview.webp)<br>**Formline (Studio)** · Architecture portfolio<br>Project gallery, case studies, and project inquiries saved in admin.<br>[Download ZIP](downloads/sanfiu-studio.zip?raw=true) · [Mobile preview](templates/portfolio/sanfiu-studio/preview-mobile.webp) · [Source & setup](templates/portfolio/sanfiu-studio) | [![Relay running on desktop](templates/product/sanfiu-relay/preview.webp)](templates/product/sanfiu-relay/preview.webp)<br>**Relay** · SaaS product landing page<br>Feature pages, a product dashboard preview, and an admin-managed waitlist.<br>[Download ZIP](downloads/sanfiu-relay.zip?raw=true) · [Mobile preview](templates/product/sanfiu-relay/preview-mobile.webp) · [Source & setup](templates/product/sanfiu-relay) |
| [![Fieldnotes running on desktop](templates/editorial/sanfiu-fieldnotes/preview.webp)](templates/editorial/sanfiu-fieldnotes/preview.webp)<br>**Fieldnotes** · Editorial magazine<br>Browsable story collection, article search, and reader signups saved in admin.<br>[Download ZIP](downloads/sanfiu-fieldnotes.zip?raw=true) · [Mobile preview](templates/editorial/sanfiu-fieldnotes/preview-mobile.webp) · [Source & setup](templates/editorial/sanfiu-fieldnotes) | |

## Run a kit locally

1. Download **one** ZIP from the gallery and extract it. Open a terminal in the folder containing `manage.py`.
2. Run the block for your operating system. Python 3.12 is the tested setup; the local database is SQLite, so you don't need Docker.

### macOS or Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo
.venv/bin/python manage.py runserver
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver
```

3. Leave the terminal open and go to [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Press **Ctrl+C** in the terminal to stop the server. After the first setup, run only the final `runserver` command to start it again from the same folder.

**Optional: edit the site in admin.** Open a second terminal in the same folder. Run `.venv/bin/python manage.py createsuperuser` on macOS/Linux or `.\.venv\Scripts\python.exe manage.py createsuperuser` on Windows. Use the username and password you choose to sign in at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

## راهنمای سریع فارسی

**این پروژه متن‌بازه و با [مجوز MIT](LICENSE) منتشر می‌شه.**

۱. از [گالری قالب‌ها](#choose-a-kit) روی **Download ZIP** بزن و فایل رو از حالت فشرده خارج کن. ترمینال رو توی پوشه‌ای باز کن که فایل `manage.py` داخلشه.  
۲. دستورهای [ویندوز](#windows-powershell) یا [مک و لینوکس](#macos-or-linux) رو کپی کن. وقتی سرور بالا اومد، توی مرورگر [این آدرس](http://127.0.0.1:8000/) رو باز کن.  
۳. برای اجرای دوباره فقط دستور آخر رو بزن. برای تغییر محتوا، اول حساب مدیر بساز و بعد وارد [پنل مدیریت](http://127.0.0.1:8000/admin/) شو.

## Make it yours

- In **Website settings** in admin, set the name, homepage headline, description, contact email, logo, cover, and optional welcome video.
- Replace the sample catalog, events, courses, or locations in your kit's admin. Catalog items with image fields accept a local upload or an external URL. Academy also includes a sample lesson video and an upload field for replacement videos.
- For an existing installation, back up the database and media, then install the updated requirements and run the new migrations. Seed commands are intended for demo databases.
- For deployment, configure your own database, media hosting, and email delivery. Password reset emails are printed to the terminal in local development.
- Studio inquiries, Relay waitlist entries, and Fieldnotes reader signups are saved under **Responses** in Django admin. They do not send email or connect to a mailing service out of the box.
- Store and marketplace checkout record orders. Live and Tickets record unpaid reservations. Real payments, ticket scanning, and live weather data require provider integrations.

See the [design review and verification notes](docs/design-review.md) for what changed and how to repeat the checks.

[Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md) · [Release archive](https://github.com/kavianpcx/Sanfiu-Starter-Kits/releases)
