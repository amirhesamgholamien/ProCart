from django.urls import path
from . import views

app_name = "website"

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("contact/", views.ContactView.as_view(), name="contact"),

    path('newsletter-subscribe/', views.NewsLetterSubscribeView.as_view(), name='newsletter-subscribe'),
    path('newsletter/confirm/<str:conf_num>/', views.NewsLetterSubscribeConfirmView.as_view(), name='newsletter-subscribe-confirm'),
    path('newsletter-unsubscribe/<str:conf_num>/', views.NewsLetterUnsubscribeView.as_view(), name='newsletter-unsubscribe'), 
]
