from django.urls import path
from tutorias import views

urlpatterns = [
    path('homeTutoria/', views.homeTutoria, name='homeTutoria'),
    path('listarTutorias/', views.listarTutorias, name='listarTutorias'),
    path('crearTutoria/', views.crearTutoria, name='crearTutoria'),
    path('editarTutoria/<int:pk>', views.editarTutoria, name='editarTutoria'),
    path('eliminarTutoria/<int:pk>', views.eliminarTutoria, name='eliminarTutoria'),
]