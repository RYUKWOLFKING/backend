"""
BLOCK COMMENT:
Módulo: clinic.models
Descripción: Modelos para la evaluación 2 (Salud Vital).
Contiene: Especialidad, Paciente, Medico, ConsultaMedica, Tratamiento, Medicamento, RecetaMedica, Seguro
Autor: TU NOMBRE
"""

from django.db import models

# CHOICES: género 
GENERO_CHOICES = (
    ('M', 'Masculino'),
    ('F', 'Femenino'),
    ('O', 'Otro'),
)

# Mejoras: estado de consulta 
ESTADO_CONSULTA = (
    ('P', 'Pendiente'),
    ('R', 'Realizada'),
    ('C', 'Cancelada'),
)

class Especialidad(models.Model):
    """
    Bloque: Especialidad
    Descripción: almacena las especialidades médicas (ej: Medicina General, Pediatría, Cardiología).
    """
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Seguro(models.Model):
    """
    Bloque: Seguro (Mejora 1 - nueva tabla)
    Descripción: información de seguros asociados a pacientes.
    """
    nombre = models.CharField(max_length=150)
    empresa = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.nombre

class Paciente(models.Model):
    """
    Bloque: Paciente
    Descripción: información básica del paciente, incluido género y seguro (FK).
    """
    rut = models.CharField(max_length=12, unique=True)  # RUT o identificador
    nombre = models.CharField(max_length=200)
    fecha_nacimiento = models.DateField()
    genero = models.CharField(max_length=1, choices=GENERO_CHOICES)
    telefono = models.CharField(max_length=50, blank=True)
    direccion = models.CharField(max_length=300, blank=True)
    seguro = models.ForeignKey(Seguro, on_delete=models.SET_NULL, null=True, blank=True, related_name='pacientes')

    def __str__(self):
        return f"{self.nombre} ({self.rut})"

class Medico(models.Model):
    """
    Bloque: Medico
    Descripción: perfil de médicos, relacionado con Especialidad.
    """
    nombre = models.CharField(max_length=200)
    especialidad = models.ForeignKey(Especialidad, on_delete=models.SET_NULL, null=True, related_name='medicos')
    telefono = models.CharField(max_length=50, blank=True)
    correo = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.nombre} - {self.especialidad.nombre if self.especialidad else 'Sin especialidad'}"

class Tratamiento(models.Model):
    """
    Bloque: Tratamiento
    Descripción: definiciones de tratamientos (nombre, descripción, duración estimada).
    """
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    duracion_dias = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.nombre

class Medicamento(models.Model):
    """
    Bloque: Medicamento
    Descripción: lista de medicamentos disponibles para recetas.
    """
    nombre = models.CharField(max_length=200)
    presentacion = models.CharField(max_length=200, blank=True)
    indicaciones = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class ConsultaMedica(models.Model):
    """
    Bloque: ConsultaMedica
    Descripción: registro de una atención médica entre un paciente y un médico.
    Mejora 2: incluye CHOICES para estado (Pendiente/Realizada/Cancelada).
    """
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='consultas')
    medico = models.ForeignKey(Medico, on_delete=models.SET_NULL, null=True, related_name='consultas')
    fecha = models.DateTimeField()
    motivo = models.TextField()
    estado = models.CharField(max_length=1, choices=ESTADO_CONSULTA, default='P')  # CHOICE implementado

    def __str__(self):
        return f"Consulta {self.id} - {self.paciente.nombre} / {self.medico.nombre if self.medico else 'Sin médico'}"

class RecetaMedica(models.Model):
    """
    Bloque: RecetaMedica
    Descripción: receta asociada a una consulta; puede tener múltiples medicamentos.
    """
    consulta = models.ForeignKey(ConsultaMedica, on_delete=models.CASCADE, related_name='recetas')
    fecha_emision = models.DateField(auto_now_add=True)
    observaciones = models.TextField(blank=True)
    medicamentos = models.ManyToManyField(Medicamento, related_name='recetas', blank=True)

    def __str__(self):
        return f"Receta {self.id} - Consulta {self.consulta.id}"
