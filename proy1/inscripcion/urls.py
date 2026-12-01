from django.urls import path
from inscripcion import views

urlpatterns = [
    path('homeInscripcion/', views.homeInscripcion, name='homeInscripcion'),
    path('listarInscripciones/', views.listarInscripciones, name='listarInscripciones'),
    path('crearInscripcion/', views.crearInscripcion, name='crearInscripcion'),
    path('editarInscripcion/<int:pk>', views.editarInscripcion, name='editarInscripcion'),
    path('eliminarInscripcion/<int:pk>', views.eliminarInscripcion, name='eliminarInscripcion'),
]