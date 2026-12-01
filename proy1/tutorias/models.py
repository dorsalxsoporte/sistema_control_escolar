from django.db import models
from usuarios.models import Docente, Alumno


class Tutoria(models.Model):
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE, verbose_name='Tutor')
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, verbose_name='Alumno Tutorado')
    fecha = models.DateField()
    motivo = models.CharField(max_length=120)
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f"Tutoría: {self.alumno} - {self.fecha}"

    class Meta:
        verbose_name_plural = 'Tutorías'