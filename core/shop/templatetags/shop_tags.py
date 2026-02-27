from django import template
from shop.models import ProductModel, ProductStatusType
register = template.Library()

@register.inclusion_tag("includes/latest-products-main.html")
def show_latest_products():
    latest_products = ProductModel.objects.filter(
        status = ProductStatusType.publish.value
    ).order_by("created_date")[:8]
    return {"latest_products":latest_products}

@register.inclusion_tag("includes/similar-products.html")
def show_similar_products(product):
    category_ids = product.category.values_list("id", flat=True)
    similar_products = ProductModel.objects.filter(
        category__id__in=category_ids, status=ProductStatusType.publish.value
    ).exclude(id=product.id).distinct()[:4]
    return {"similar_products":similar_products}