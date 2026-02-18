from django.shortcuts import render
from django.views.generic import TemplateView, DetailView, ListView
from django.core.exceptions import FieldError
from .models import ProductModel, ProductStatusType, ProductCategoryModel

# Create your views here.

class ShopProductGridView(ListView):
    template_name = "shop/product-grid.html"

    def get_paginate_by(self, queryset):
        if per_page:= self.request.GET.get("per_page"):
            return per_page
        return 9
         

    def get_queryset(self):
        queryset = ProductModel.objects.filter(status=ProductStatusType.publish.value)
   
        if search_q:=self.request.GET.get('q'):
            queryset = queryset.filter(title__icontains=search_q)
            
        if category:=self.request.GET.get('category'):
            queryset = queryset.filter(category__slug=category)

        if min_price:=self.request.GET.get('min_price'):
            queryset = queryset.filter(price__gte=min_price)

        if max_price:=self.request.GET.get('max_price'):
            queryset = queryset.filter(price__lte=max_price)

        if order_by:=self.request.GET.get('order_by'):
            try:
                queryset = queryset.order_by(order_by)
            except FieldError:
                raise 
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_items"] = self.get_queryset().count()
        context["categories"] = ProductCategoryModel.objects.all()
        return context
    
class ShopProductDetailView(DetailView):
    template_name = "shop/product-detail.html"
    queryset = ProductModel.objects.filter(status=ProductStatusType.publish.value)
