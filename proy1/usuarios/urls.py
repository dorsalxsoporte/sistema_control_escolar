from django.urls import path
from usuarios import views

urlpatterns = [
    # CRUD Alumnos
    path('listarAlumnos/', views.listarAlumnos, name='listarAlumnos'),
    path('crearAlumno/', views.crearAlumno, name='crearAlumno'),
    path('editarAlumno/<int:pk>', views.editarAlumno, name='editarAlumno'),
    path('eliminarAlumno/<int:pk>', views.eliminarAlumno, name='eliminarAlumno'),

    # CRUD Docentes
    path('listarDocentes/', views.listarDocentes, name='listarDocentes'),
    path('crearDocente/', views.crearDocente, name='crearDocente'),
    path('editarDocente/<int:pk>', views.editarDocente, name='editarDocente'),
    path('eliminarDocente/<int:pk>', views.eliminarDocente, name='eliminarDocente'),
]