from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from inscripcion.models import Inscripcion
from inscripcion.forms import InscripcionForm


@login_required
def homeInscripcion(request):
    return redirect('listarInscripciones')


@login_required
def listarInscripciones(request):
    inscripciones = Inscripcion.objects.select_related('alumno', 'materia', 'aula').all()
    return render(request, 'listarInscripciones.html', {'inscripciones': inscripciones})


@login_required
def crearInscripcion(request):
    if request.method == 'POST':
        form = InscripcionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarInscripciones')
    else:
        form = InscripcionForm()
    return render(request, 'crearInscripcion.html', {'form': form})


@login_required
def editarInscripcion(request, pk):
    inscripcion = Inscripcion.objects.get(pk=pk)
    if request.method == 'GET':
        form = InscripcionForm(instance=inscripcion)
    else:
        form = InscripcionForm(request.POST, instance=inscripcion)
        if form.is_valid():
            form.save()
            return redirect('listarInscripciones')
    return render(request, 'crearInscripcion.html', {'form': form})


@login_required
def eliminarInscripcion(request, pk):
    inscripcion = Inscripcion.objects.get(pk=pk)
    if request.method == 'POST':
        inscripcion.delete()
        return redirect('listarInscripciones')
    return render(request, 'eliminarInscripcion.html', {'inscripcion': inscripcion})