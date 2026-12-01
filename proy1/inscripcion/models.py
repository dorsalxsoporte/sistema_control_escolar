from django.db import models
from usuarios.models import Alumno
from catalogos.models import Materia, Aula


class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE)
    periodo = models.CharField(max_length=30, default='Ago-Dic 2026')
    fecha_inscripcion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.alumno.matricula} - {self.materia.nombre} ({self.periodo})"

    class Meta:
        verbose_name_plural = 'Inscripciones'