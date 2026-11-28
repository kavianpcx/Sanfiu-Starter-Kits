from zoneinfo import ZoneInfo

from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from sitekit.models import SavedPlace

from .models import ClockCity


def clock_home(request):
    locations = ClockCity.objects.filter(is_active=True)
    query = request.GET.get("q", "").strip()
    matches = locations
    if query:
        matches = locations.filter(Q(name__icontains=query) | Q(region__icontains=query) | Q(timezone_name__icontains=query))
    now = timezone.now()
    clocks = [
        {"city": city, "local_time": now.astimezone(ZoneInfo(city.timezone_name))}
        for city in matches
    ]
    return render(request, "portal/clock_home.html", {
        "clocks": clocks, "locations": locations, "query": query, "server_now": now,
    })


def clock_city(request, slug):
    city = get_object_or_404(ClockCity, is_active=True, slug=slug)
    now = timezone.now()
    saved = request.user.is_authenticated and SavedPlace.objects.filter(user=request.user, slug=slug).exists()
    return render(request, "portal/clock_city.html", {
        "city": city,
        "local_time": now.astimezone(ZoneInfo(city.timezone_name)),
        "server_now": now,
        "saved": saved,
    })
