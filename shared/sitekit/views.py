from django.apps import apps
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import SignupForm
from .models import SavedPlace


def signup(request):
    if request.user.is_authenticated:
        return redirect("sitekit:account")
    form = SignupForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        login(request, form.save())
        return redirect("sitekit:account")
    return render(request, "sitekit/auth.html", {"form": form, "heading": "Create an account", "is_signup": True})


def place_queryset():
    model, visibility_field = settings.SITEKIT_PLACES
    return apps.get_model(model).objects.filter(**{visibility_field: True})


@login_required(login_url="sitekit:login")
def account(request):
    relation = getattr(settings, "SITEKIT_ACTIVITY", None)
    entries = getattr(request.user, relation).all() if relation else None
    places = None
    if getattr(settings, "SITEKIT_PLACES", None):
        saved = SavedPlace.objects.filter(user=request.user)
        places = place_queryset().filter(slug__in=saved.values("slug"))
    return render(request, "sitekit/account.html", {"entries": entries, "places": places})


@require_POST
@login_required(login_url="sitekit:login")
def save_place(request, slug):
    if not getattr(settings, "SITEKIT_PLACES", None):
        raise Http404
    city = get_object_or_404(place_queryset(), slug=slug)
    saved = SavedPlace.objects.filter(user=request.user, slug=slug)
    if request.POST.get("action") == "remove":
        saved.delete()
    else:
        SavedPlace.objects.get_or_create(user=request.user, slug=slug)
    return redirect(city.get_absolute_url())
