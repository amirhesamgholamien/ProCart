from django.shortcuts import render
from django.contrib.auth import views as auth_views
from django.views import View
from accounts.forms import AuthenticationForm
# Create your views here.
from .forms import CeleryPasswordResetForm # فرمی که الان ساختیم
from django.urls import reverse_lazy



class LoginView(auth_views.LoginView):
    template_name = "accounts/login.html"
    form_class = AuthenticationForm
    redirect_authenticated_user = True

class LogoutView(auth_views.LogoutView):
    pass


class PasswordResetView(auth_views.PasswordResetView):
    template_name = "accounts/password_reset.html" # صفحه فرم HTML شما
    form_class = CeleryPasswordResetForm # استفاده از فرم متصل به سلری
    success_url = reverse_lazy("accounts:password-reset-done") # صفحه‌ای که بعد از زدن دکمه نشان داده می‌شود
    
class CustomPasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    success_url = reverse_lazy("accounts:password-reset-complete")

class PasswordResetDoneView(auth_views.PasswordResetDoneView):
    template_name="accounts/password_reset_done.html"