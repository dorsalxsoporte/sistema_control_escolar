from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from catalogos.models import Carrera, Plan, Materia, Aula
from usuarios.models import Alumno, Docente
from inscripcion.models import Inscripcion
from tutorias.models import Tutoria


def iniciar_sesion(request):
    if request.user.is_authenticated:
        return redirect('home')

    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            siguiente = request.GET.get('next')
            return redirect(siguiente if siguiente else 'home')
        else:
            error = 'Usuario o contraseña incorrectos. Verifica tus credenciales.'

    return render(request, 'login.html', {'error': error})


def cerrar_sesion(request):
    logout(request)
    return redirect('login')


@login_required
def home(request):
    context = {
        # Métricas de Catálogos
        'total_carreras': Carrera.objects.count(),
        'total_planes': Plan.objects.count(),
        'total_materias': Materia.objects.count(),
        'total_aulas': Aula.objects.count(),
        # Métricas de Gestión Escolar
        'total_alumnos': Alumno.objects.count(),
        'total_docentes': Docente.objects.count(),
        'total_inscripciones': Inscripcion.objects.count(),
        'total_tutorias': Tutoria.objects.count(),
        # Actividad reciente
        'inscripciones_recientes': Inscripcion.objects.select_related('alumno', 'materia', 'aula').order_by('-id')[:5],
        'tutorias_recientes': Tutoria.objects.select_related('docente', 'alumno').order_by('-fecha')[:5],
    }
    return render(request, 'index.html', context)


@login_required
def json(request):
    data = {'numControl': '23379020', 'nombre': 'Victor', 'semestre': 7}
    return JsonResponse(data)


@login_required
def html(request):
    return render(request, 'index.html')