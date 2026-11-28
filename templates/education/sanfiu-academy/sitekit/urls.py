from django.conf import settings
from django.contrib.auth import views as auth
from django.urls import path, reverse_lazy

from . import views

app_name = "sitekit"
urlpatterns = [
    path("password/reset/", auth.PasswordResetView.as_view(
        template_name="sitekit/auth.html",
        email_template_name="sitekit/reset_email.txt",
        subject_template_name="sitekit/reset_subject.txt",
        extra_context={"heading": "Reset password"},
        success_url=reverse_lazy("sitekit:reset_sent"),
    ), name="password_reset"),
    path("password/reset/sent/", auth.PasswordResetDoneView.as_view(
        template_name="sitekit/notice.html",
        extra_context={"heading": "Check your email", "notice": "If an eligible account exists, a reset link has been sent."},
    ), name="reset_sent"),
    path("password/reset/<uidb64>/<token>/", auth.PasswordResetConfirmView.as_view(
        template_name="sitekit/auth.html",
        extra_context={"heading": "Choose a new password"},
        success_url=reverse_lazy("sitekit:reset_complete"),
    ), name="reset_confirm"),
    path("password/reset/complete/", auth.PasswordResetCompleteView.as_view(
        template_name="sitekit/notice.html",
        extra_context={"heading": "Password updated", "notice": "You can now sign in with your new password."},
    ), name="reset_complete"),
]

if settings.SITEKIT_PUBLIC_ACCOUNT:
    urlpatterns += [
        path("sign-in/", auth.LoginView.as_view(
            template_name="sitekit/auth.html",
            extra_context={"heading": "Sign in", "is_login": True},
            next_page=reverse_lazy("sitekit:account"),
        ), name="login"),
        path("sign-up/", views.signup, name="signup"),
        path("sign-out/", auth.LogoutView.as_view(next_page="/"), name="logout"),
        path("", views.account, name="account"),
        path("places/<slug:slug>/", views.save_place, name="save_place"),
    ]
