from django.urls import path
from catalogos import views

urlpatterns = [
    path('homeCatalogos/', views.homeCatalogos, name='homeCatalogos'),

    # CRUD Carreras
    path('listarCarreras/', views.listarCarreras, name='listarCarreras'),
    path('crearCarreras/', views.crearCarreras, name='crearCarreras'),
    path('editarCarreras/<int:pk>', views.editarCarreras, name='editarCarreras'),
    path('eliminarCarreras/<int:pk>', views.eliminarCarreras, name='eliminarCarreras'),

    # CRUD Planes de Estudio
    path('listarPlanes/', views.listarPlanes, name='listarPlanes'),
    path('crearPlanes/', views.crearPlanes, name='crearPlanes'),
    path('editarPlanes/<int:pk>', views.editarPlanes, name='editarPlanes'),
    path('eliminarPlanes/<int:pk>', views.eliminarPlanes, name='eliminarPlanes'),

    # CRUD Materias
    path('listarMaterias/', views.listarMaterias, name='listarMaterias'),
    path('crearMaterias/', views.crearMaterias, name='crearMaterias'),
    path('editarMaterias/<int:pk>', views.editarMaterias, name='editarMaterias'),
    path('eliminarMaterias/<int:pk>', views.eliminarMaterias, name='eliminarMaterias'),

    # CRUD Aulas
    path('listarAulas/', views.listarAulas, name='listarAulas'),
    path('crearAulas/', views.crearAulas, name='crearAulas'),
    path('editarAulas/<int:pk>', views.editarAulas, name='editarAulas'),
    path('eliminarAulas/<int:pk>', views.eliminarAulas, name='eliminarAulas'),
]