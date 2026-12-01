from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rutas de las aplicaciones del sistema
    path('', include('generales.urls')),
    path('catalogos/', include('catalogos.urls')),
    path('usuarios/', include('usuarios.urls')),
    path('inscripcion/', include('inscripcion.urls')),
    path('tutoria/', include('tutorias.urls')),
]