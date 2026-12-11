from django.contrib import admin

from .models import SiteProfile


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    fields = ("name", "hero_title", "hero_description", "contact_email", "logo", "cover", "video", "video_description")

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not SiteProfile.objects.exists()
