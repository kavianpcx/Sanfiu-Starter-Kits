from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("features/", views.index, name="index"),
    path("features/<slug:slug>/", views.detail, name="detail"),
    path("contact/", views.contact, name="contact"),
    path("contact/received/", views.received, name="received"),
]
