from django_filters.rest_framework import Filter, FilterSet
from.models import Product

class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'category': ['exact'],
            'product_type': ['exact'],
            'price': ['gt', 'lt'],
        }