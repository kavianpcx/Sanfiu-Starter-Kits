from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_safe
from .forms import ContactForm
from .models import Entry, Response

def entries():
    return Entry.objects.filter(is_published=True)

def context(**data):
    return {"kit": settings.KIT, **data}

@require_safe
def home(request):
    return render(request, "home.html", context(items=entries()[:3]))

@require_safe
def index(request):
    queryset = entries()
    category = request.GET.get("category", "").strip()[:60]
    query = request.GET.get("q", "").strip()[:120]
    categories = queryset.order_by("category").values_list("category", flat=True).distinct()
    if category:
        queryset = queryset.filter(category=category)
    if query:
        queryset = queryset.filter(Q(title__icontains=query) | Q(description__icontains=query))
    items = Paginator(queryset, 12).get_page(request.GET.get("page"))
    filters = request.GET.copy()
    filters.pop("page", None)
    return render(request, "index.html", context(items=items, filters=filters.urlencode(), categories=categories, category=category, query=query))

@require_safe
def detail(request, slug):
    entry = get_object_or_404(entries(), slug=slug)
    return render(request, "detail.html", context(entry=entry, related=entries().exclude(pk=entry.pk)[:2]))

@require_http_methods(["GET", "POST"])
def contact(request):
    user = request.user if request.user.is_authenticated else None
    form = ContactForm(request.POST if request.method == "POST" else None, initial={"email": user.email} if user else None)
    if request.method == "POST" and form.is_valid():
        fields = form.cleaned_data
        record = {"email": fields["email"].strip().lower(), "user": user}
        if settings.KIT["key"] == "studio":
            Response.objects.create(**record, name=fields["name"], message=fields["message"])
        else:
            Response.objects.get_or_create(email=record["email"], defaults={"user": user})
        return redirect("received")
    return render(request, "contact.html", context(form=form))

@require_safe
def received(request):
    return render(request, "received.html", context())
