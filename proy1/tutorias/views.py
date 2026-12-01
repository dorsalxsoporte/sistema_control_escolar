from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from tutorias.models import Tutoria
from tutorias.forms import TutoriaForm


@login_required
def homeTutoria(request):
    return redirect('listarTutorias')


@login_required
def listarTutorias(request):
    tutorias = Tutoria.objects.select_related('docente', 'alumno').all()
    return render(request, 'listarTutorias.html', {'tutorias': tutorias})


@login_required
def crearTutoria(request):
    if request.method == 'POST':
        form = TutoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarTutorias')
    else:
        form = TutoriaForm()
    return render(request, 'crearTutoria.html', {'form': form})


@login_required
def editarTutoria(request, pk):
    tutoria = Tutoria.objects.get(pk=pk)
    if request.method == 'GET':
        form = TutoriaForm(instance=tutoria)
    else:
        form = TutoriaForm(request.POST, instance=tutoria)
        if form.is_valid():
            form.save()
            return redirect('listarTutorias')
    return render(request, 'crearTutoria.html', {'form': form})


@login_required
def eliminarTutoria(request, pk):
    tutoria = Tutoria.objects.get(pk=pk)
    if request.method == 'POST':
        tutoria.delete()
        return redirect('listarTutorias')
    return render(request, 'eliminarTutoria.html', {'tutoria': tutoria})