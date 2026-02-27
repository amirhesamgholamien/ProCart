from django.urls import path
from . import views

from django.contrib.auth import views as auth_views

app_name = "accounts"

urlpatterns = [
    # path("register", views.RegisterView.as_view(), name="register"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path('password-reset/', views.PasswordResetView.as_view(), name='password-reset'),
    path('password-reset-confirm/<uidb64>/<token>/', views.CustomPasswordResetConfirmView.as_view(), name='password-reset-confirm'),

    # ۲. صفحه‌ای که به کاربر می‌گوید: "ایمیل را چک کن"
    path('password-reset/done/', views.PasswordResetDoneView.as_view(),name='password-reset-done'),

    path('password-reset-complete/', 
    auth_views.PasswordResetCompleteView.as_view(template_name="accounts/password_reset_complete.html"), 
    name='password-reset-complete'),

   
]