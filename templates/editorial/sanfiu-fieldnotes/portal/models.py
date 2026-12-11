from django.conf import settings
from django.db import models

class Entry(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=60, db_index=True)
    description = models.CharField(max_length=250)
    body = models.TextField()
    meta = models.CharField(max_length=90, blank=True)
    demo_art = models.CharField(max_length=80, blank=True)
    image = models.ImageField(upload_to="entries/", blank=True)
    image_alt = models.CharField(max_length=160, blank=True)
    is_published = models.BooleanField(default=False, db_index=True)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["position", "title"]

    def __str__(self):
        return self.title

class Response(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100, blank=True)
    message = models.TextField(blank=True, max_length=2000)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"Response #{self.pk}"
