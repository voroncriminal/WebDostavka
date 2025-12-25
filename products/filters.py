import django_filters
from .models import Product, Category


class ProductFilter(django_filters.FilterSet):
    """Фильтр для товаров"""

    # Фильтр по цене
    min_price = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='gte',
        label='Цена от'
    )

    max_price = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='lte',
        label='Цена до'
    )

    # Поиск по названию
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains',
        label='Поиск'
    )

    class Meta:
        model = Product
        fields = ['category', 'is_available']