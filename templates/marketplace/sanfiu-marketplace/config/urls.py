from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Sanfiu Marketplace management"

urlpatterns = [
    path("account/settings/", include("sitekit.urls")),
    path("admin/", admin.site.urls),
    path("", include("marketplace.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
