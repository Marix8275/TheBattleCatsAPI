import django_filters
from .models import Cat

class CatFilter(django_filters.FilterSet):

    # Búsqueda parcial en texto
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    description = django_filters.CharFilter(field_name='description', lookup_expr='icontains')
    abilities = django_filters.CharFilter(field_name='abilities', lookup_expr='icontains')
    form = django_filters.CharFilter(field_name='form', lookup_expr='icontains')

    class Meta:
        model = Cat
        fields = []  # se definen explícitamente arriba