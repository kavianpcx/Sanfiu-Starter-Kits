
from .models import SiteProfile


def website(request):
    return {
        "site_profile": SiteProfile.objects.first(),
    }
