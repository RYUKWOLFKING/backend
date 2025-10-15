from django.urls import path, include
from rest_framework import routers
from . import views_api


router = routers.DefaultRouter()
router.register(r'especialidades', views_api.EspecialidadViewSet)
router.register(r'seguros', views_api.SeguroViewSet)
router.register(r'pacientes', views_api.PacienteViewSet)
router.register(r'medicos', views_api.MedicoViewSet)
router.register(r'consultas', views_api.ConsultaMedicaViewSet)
router.register(r'tratamientos', views_api.TratamientoViewSet)
router.register(r'medicamentos', views_api.MedicamentoViewSet)
router.register(r'recetas', views_api.RecetaMedicaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]



