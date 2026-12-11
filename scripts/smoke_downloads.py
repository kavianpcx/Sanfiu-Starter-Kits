"""Exercise the primary workflows from clean copies of the downloadable ZIPs."""

import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from package_templates import should_include

ROOT = Path(__file__).resolve().parents[1]

DETAILS = {
    "academy": "/courses/designing-with-intention/",
    "devices": "/devices/aster-one-pro/",
    "live": "/events/after-hours-live-jazz/",
    "market": "/products/pocket-camera-m2/",
    "marketplace": "/products/everyday-pack/",
    "tickets": "/events/the-last-comet/",
    "weather": "/cities/san-francisco/",
    "world-clock": "/cities/new-york/",
    "studio": "/projects/courtyard-house/",
    "relay": "/features/release-board/",
    "fieldnotes": "/stories/the-long-way-home/",
}

SIGNUP = {
    "academy": "/accounts/signup/",
    "market": "/accounts/signup/",
    "tickets": "/accounts/buyer-signup/",
}

LOGIN = {
    "academy": "/accounts/login/",
    "market": "/accounts/login/",
    "tickets": "/accounts/buyer-login/",
}

ACCOUNT = {
    "academy": "/learn/",
    "market": "/account/",
    "tickets": "/account/tickets/",
}

PASSWORD = "Sample_user-password72!"
EMAIL = "visitor@example.test"


def exercise(name):
    os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
    import django

    django.setup()

    from django.apps import apps
    from django.contrib.auth import get_user_model
    from django.contrib.staticfiles import finders
    from django.core import mail
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.test import Client, override_settings
    from django.urls import reverse
    from PIL import Image

    from sitekit.models import SiteProfile

    def get(path):
        response = client.get(path)
        assert response.status_code == 200, (path, response.status_code)
        return response.content

    def post(path, fields, status=302):
        response = client.post(path, fields)
        assert response.status_code == status, (path, response.status_code)
        return response

    def item(model, path=DETAILS[name]):
        return apps.get_model(model).objects.get(slug=path.strip("/").split("/")[-1])

    user = get_user_model()
    with override_settings(
        ALLOWED_HOSTS=["testserver"],
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    ):
        client = Client()
        home = get("/")
        detail = DETAILS[name]
        get(detail)
        if name not in {"world-clock", "studio", "relay", "fieldnotes"}:
            assert b"/static/demo/" in home
        staff = user.objects.create_superuser("staffuser", "staff@example.test", PASSWORD)
        client.force_login(staff)
        assert b"Website settings" in get("/admin/")
        from io import BytesIO

        cover = BytesIO()
        Image.new("RGB", (12, 12), "#315864").save(cover, format="PNG")
        post("/admin/sitekit/siteprofile/add/", {
            "name": "Sample Website",
            "hero_title": "A different homepage",
            "hero_description": "Styled content from the admin panel.",
            "contact_email": EMAIL,
            "cover": SimpleUploadedFile("cover.png", cover.getvalue(), content_type="image/png"),
        })
        assert SiteProfile.objects.get().cover.name
        assert b"A different homepage" in get("/")
        client.logout()

        signup = SIGNUP.get(name, "/account/settings/sign-up/")
        login = LOGIN.get(name, "/account/settings/sign-in/")
        account = ACCOUNT.get(name, "/account/settings/")
        get(signup)
        get(login)
        post(signup, {"username": "visitor", "email": EMAIL, "password1": PASSWORD, "password2": PASSWORD})
        assert user.objects.get(username="visitor").email == EMAIL
        get(account)
        client.logout()
        post(login, {"username": "visitor", "password": PASSWORD})
        get(account)
        post(reverse("sitekit:password_reset"), {"email": EMAIL})
        assert len(mail.outbox) == 1
        assert "http://testserver/account/settings/password/reset/" in mail.outbox[0].body

        if name in {"market", "marketplace"}:
            app = "catalog" if name == "market" else name
            product = item(f"{app}.Product")
            post(f"/cart/add/{product.pk}/", {"quantity": 1})
            order = post("/checkout/", {
                "full_name": "Example Visitor", "email": EMAIL, "phone": "5550100",
                "city": "Example City", "address": "123 Example Street",
            })
            get(order["Location"])
            assert apps.get_model(f"{app}.Order").objects.filter(user__username="visitor").exists()
            get(account)
        elif name == "live":
            booking = post(f"{detail}book/", {
                "attendee_name": "Example Visitor", "email": EMAIL, "phone": "5550100", "quantity": 1,
            })
            get(booking["Location"])
            assert b"After Hours" in get(account)
        elif name == "academy":
            course = item("academy.Course")
            lesson = course.published_lessons.first()
            lesson_path = f"{detail}lessons/{lesson.slug}/"
            post(f"{detail}enroll/", {})
            assert b"course-preview.mp4" in get(lesson_path)
            assert finders.find("demo/course-preview.mp4")
            post(f"{lesson_path}complete/", {})
            assert apps.get_model("academy.LessonProgress").objects.filter(completed=True).exists()
        elif name == "devices":
            post(detail, {"name": "Example Visitor", "email": EMAIL, "message": "A sample product inquiry."})
            assert b"Aster One Pro" in get(account)
        elif name == "tickets":
            event = item("portal.Event")
            offer = event.ticket_listings.filter(is_published=True).first()
            prefix = str(offer.pk)
            order = post(f"/tickets/{prefix}/buy/", {
                f"{prefix}-buyer_name": "Example Visitor", f"{prefix}-buyer_email": EMAIL, f"{prefix}-quantity": 1,
            })
            get(order["Location"])
            assert b"The Last Comet" in get(account)
            client.logout()
            get("/accounts/login/")
            get("/sell/apply/")
            post("/sell/apply/", {
                "username": "test-seller", "display_name": "Example Tickets",
                "email": "seller@example.test", "password1": PASSWORD, "password2": PASSWORD,
            })
            get("/sell/")
        elif name in {"studio", "relay", "fieldnotes"}:
            fields = {"email": EMAIL}
            if name == "studio":
                fields |= {"name": "Example Studio Client", "message": "A proposal for a small residential renovation."}
            get("/contact/")
            response = post("/contact/", fields)
            assert response["Location"] == "/contact/received/"
            get(response["Location"])
            assert apps.get_model("portal.Response").objects.filter(email=EMAIL).count() == 1
        elif name in {"weather", "world-clock"}:
            slug = detail.strip("/").split("/")[-1]
            route = reverse("sitekit:save_place", kwargs={"slug": slug})
            post(route, {"action": "save"})
            post(route, {"action": "save"})
            assert f'href="{detail}"'.encode() in get(account)
            post(route, {"action": "remove"})
            assert b"Open a city and use" in get(account)
            from sitekit.models import SavedPlace

            assert not SavedPlace.objects.filter(user__username="visitor").exists()
            if name == "weather":
                assert b"<h1>Austin" in get("/?q=Austin")
                assert b"No cities match" in get("/?q=missing-city")
            else:
                assert get("/?q=Tokyo").count(b"<option ") > 2


def main():
    with TemporaryDirectory() as directory:
        for name in DETAILS:
            archive = ROOT / "downloads" / f"sanfiu-{name}.zip"
            with ZipFile(archive) as zipped:
                assert zipped.testzip() is None
                for filename in ("preview.webp", "preview-mobile.webp", ".env.example"):
                    assert f"{archive.stem}/{filename}" in zipped.namelist(), (archive.name, filename)
                source, = (ROOT / "templates").glob("*/" + archive.stem)
                expected = {
                    path.relative_to(source.parent).as_posix(): path
                    for path in source.rglob("*")
                    if path.is_file() and should_include(path.relative_to(source.parent))
                }
                members = zipped.namelist()
                assert len(members) == len(set(members)) and set(members) == set(expected), archive.name
                assert all(zipped.read(member) == path.read_bytes() for member, path in expected.items()), archive.name
                zipped.extractall(directory)
            kit = Path(directory) / archive.stem
            for arguments in (("migrate", "--noinput"), ("seed_demo",), ("check",), ("makemigrations", "--check", "--dry-run")):
                subprocess.run([sys.executable, "manage.py", *arguments], cwd=kit, check=True, stdout=subprocess.DEVNULL)
            environment = os.environ.copy()
            environment["PYTHONPATH"] = str(kit)
            subprocess.run([sys.executable, __file__, name], cwd=kit, env=environment, check=True)
            print(f"{archive.name}: passed", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        exercise(sys.argv[1])
    else:
        main()
