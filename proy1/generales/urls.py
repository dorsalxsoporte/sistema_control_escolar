from django.urls import path
from generales import views

urlpatterns = [
    path('', views.home, name='index'),
    path('home/', views.home, name='home'),
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('json/', views.json, name='json'),
    path('html/', views.html, name='html'),
]