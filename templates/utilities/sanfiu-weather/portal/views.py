from datetime import timedelta

from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from sitekit.models import SavedPlace

from .models import WeatherCity


def weather_home(request):
    cities = WeatherCity.objects.filter(is_published=True)
    query = request.GET.get("q", "").strip()
    if query:
        cities = cities.filter(Q(name__icontains=query) | Q(region__icontains=query))
    featured = cities.first()
    hourly = featured.hourly_forecasts.filter(forecast_at__gte=timezone.now() - timedelta(minutes=30))[:8] if featured else []
    return render(request, "portal/weather_home.html", {
        "cities": cities, "featured_city": featured, "featured_hours": hourly,
        "featured_forecasts": featured.forecasts.filter(forecast_date__gte=timezone.localdate())[:5] if featured else [],
        "query": query,
    })


def city_detail(request, slug):
    city = get_object_or_404(WeatherCity, slug=slug, is_published=True)
    hourly = city.hourly_forecasts.filter(forecast_at__gte=timezone.now() - timedelta(minutes=30))[:10]
    saved = request.user.is_authenticated and SavedPlace.objects.filter(user=request.user, slug=slug).exists()
    return render(request, "portal/city_detail.html", {
        "city": city,
        "forecasts": city.forecasts.filter(forecast_date__gte=timezone.localdate())[:10],
        "hourly": hourly,
        "saved": saved,
    })
