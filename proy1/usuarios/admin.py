from django.contrib import admin
from usuarios.models import Alumno, Docente

admin.site.register(Alumno)
admin.site.register(Docente)