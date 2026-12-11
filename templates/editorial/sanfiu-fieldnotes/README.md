# Fieldnotes — Sanfiu Fieldnotes

Stories about places, the people who shape them and the good things we notice when we stay awhile.

[Desktop preview](preview.webp) · [Mobile preview](preview-mobile.webp)

## Run this kit

From the extracted folder:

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

On Windows PowerShell use `.venv\Scripts\Activate.ps1` and `Copy-Item .env.example .env`.

Open [the site](http://127.0.0.1:8000/) or [Django admin](http://127.0.0.1:8000/admin/). Edit **Website settings** for the brand, headline, description, and cover. Edit **Entries** for the published content, order, and images. Provide alternative text for uploaded photos where they add information. Read stored form submissions in **Responses**. Replace the sample entries and art before publishing.

Subscribe to the local issue list. Entries are stored privately for editors; connect a mailing service before sending a newsletter.

For production, set a private random secret, disable debug mode, set the allowed hosts, deploy over HTTPS, and configure static and media hosting. Add abuse/rate controls to public forms and configure SMTP for account emails. No analytics, payments, marketing-email delivery, or external images are built in.

Original SVG sample art and the project are MIT licensed.
