from django.db import models
from catalogos.models import Carrera


class Alumno(models.Model):
    matricula = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=60)
    correo = models.EmailField(max_length=100)
    semestre = models.IntegerField(default=1)
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.matricula} - {self.nombre} {self.apellidos}"


class Docente(models.Model):
    num_empleado = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=60)
    correo = models.EmailField(max_length=100)
    especialidad = models.CharField(max_length=80)

    def __str__(self):
        return f"{self.num_empleado} - {self.nombre} {self.apellidos}"