"""
BLOCK COMMENT:
Vistas basadas en clases para CRUD vía templates (no admin).
"""

from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import Paciente
from django.shortcuts import render
from templates import paciente
def home_view(request):
    return render(request, 'home.html')

def contacto_view(request):
    return render(request, 'contacto.html')


class PacienteListView(ListView):
    model = Paciente
    template_name = 'lista.html'
    context_object_name = 'pacientes'

class PacienteCreateView(CreateView):
    model = Paciente
    template_name = 'paciente_form.html'
    fields = ['rut','nombre','fecha_nacimiento','genero','telefono','direccion','seguro']
    success_url = reverse_lazy('paciente_list')

class PacienteUpdateView(UpdateView):
    model = Paciente
    template_name = 'paciente_form.html'
    fields = ['rut','nombre','fecha_nacimiento','genero','telefono','direccion','seguro']
    success_url = reverse_lazy('paciente_list')

class PacienteDeleteView(DeleteView):
    model = Paciente
    template_name = 'paciente_confirm_delete.html'
    success_url = reverse_lazy('paciente_list')

from django.shortcuts import render

def especialidad_lista(request):
    # Tu lógica aquí
    return render(request, 'especialidad_lista.html')



