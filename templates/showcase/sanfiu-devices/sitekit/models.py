from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.db import models


class SiteProfile(models.Model):
    name = models.CharField(max_length=80, blank=True)
    hero_title = models.CharField(max_length=120, blank=True)
    hero_description = models.CharField(max_length=300, blank=True)
    contact_email = models.EmailField(blank=True)
    logo = models.ImageField(upload_to="branding/", blank=True)
    cover = models.ImageField(upload_to="branding/", blank=True)
    video = models.FileField(
        upload_to="videos/",
        validators=[FileExtensionValidator(["mp4", "webm"])],
        blank=True,
    )
    video_description = models.TextField(blank=True, help_text="Text alternative or transcript for the video.")

    class Meta:
        verbose_name = "website settings"
        verbose_name_plural = "website settings"

    def __str__(self):
        return self.name or "Website settings"


class SavedPlace(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    slug = models.SlugField(max_length=200)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "slug"], name="unique_saved_place")
        ]
