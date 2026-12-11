from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from sitekit.models import SiteProfile
from .models import Entry, Response


class StarterJourneyTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo")

    def test_seed_can_run_twice_without_overwriting_content(self):
        item = Entry.objects.first()
        item.title = "An edited headline"
        item.save()
        call_command("seed_demo")
        self.assertEqual(Entry.objects.count(), 3)
        item.refresh_from_db()
        self.assertEqual(item.title, "An edited headline")

    def test_draft_is_hidden_and_search_filters_published_entries(self):
        entry = Entry.objects.first()
        entry.is_published = False
        entry.save()
        self.assertEqual(self.client.get(reverse("detail", args=[entry.slug])).status_code, 404)
        self.assertNotContains(self.client.get(reverse("index")), entry.title)
        result = self.client.get(reverse("index"), {"q": entry.title, "category": entry.category})
        self.assertContains(result, "0 results")

    def test_brand_changes_reflected_on_home(self):
        SiteProfile.objects.create(name="Our studio", hero_title="A new homepage")
        self.assertContains(self.client.get(reverse("home")), "A new homepage")
        self.assertContains(self.client.get(reverse("home")), "Our studio")

    def test_form_reports_validation_and_persists_valid_submission(self):
        url = reverse("contact")
        payload = {"email": "visitor@example.test"}
        if settings.KIT["key"] == "studio":
            payload.update(name="Sample Visitor", message="Renovate a reading room.")
        invalid = self.client.post(url, {**payload, "email": "incorrect-email"})
        self.assertContains(invalid, "Enter a valid email address")
        self.assertFalse(Response.objects.exists())
        self.assertRedirects(self.client.post(url, payload), reverse("received"))
        response = Response.objects.get()
        self.assertEqual(response.email, payload["email"])
        if settings.KIT["key"] == "studio":
            self.assertEqual(response.message, payload["message"])
        else:
            self.assertRedirects(self.client.post(url, {"email": "VISITOR@example.test"}), reverse("received"))
            self.assertEqual(Response.objects.count(), 1)

    def test_admin_inbox_not_public_and_form_requires_csrf(self):
        inbox = reverse("admin:portal_response_changelist")
        self.assertRedirects(self.client.get(inbox), reverse("admin:login") + "?next=" + inbox)
        strict_client = Client(enforce_csrf_checks=True)
        self.assertEqual(strict_client.post(reverse("contact"), {"email": "visitor@example.test"}).status_code, 403)
        staff = get_user_model().objects.create_superuser("editor", "editor@example.test", "Only used for a test")
        self.client.force_login(staff)
        self.assertEqual(self.client.get(inbox).status_code, 200)
