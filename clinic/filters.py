import django_filters
from .models import ConsultaMedica

class ConsultaFilter(django_filters.FilterSet):
    fecha_desde = django_filters.DateFilter(field_name='fecha', lookup_expr='date__gte')
    fecha_hasta = django_filters.DateFilter(field_name='fecha', lookup_expr='date__lte')

    class Meta:
        model = ConsultaMedica
        fields = ['medico', 'paciente', 'estado', 'fecha_desde', 'fecha_hasta']
