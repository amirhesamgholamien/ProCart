from django.urls import path
from . import views

app_name = "shop"

urlpatterns = [
    path('product/grid', views.ShopProductGridView.as_view(), name="product-list"),
    path(r'product/(?p<slug>[-\w]+)/detail/', views.ShopProductDetailView.as_view(), name="product-detail"),
]
