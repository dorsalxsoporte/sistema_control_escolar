from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from usuarios.models import Alumno, Docente
from usuarios.forms import AlumnoForm, DocenteForm


# ==================== ALUMNOS ====================
@login_required
def listarAlumnos(request):
    alumnos = Alumno.objects.select_related('carrera').all()
    return render(request, 'listarAlumnos.html', {'alumnos': alumnos})


@login_required
def crearAlumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarAlumnos')
    else:
        form = AlumnoForm()
    return render(request, 'crearAlumno.html', {'form': form})


@login_required
def editarAlumno(request, pk):
    alumno = Alumno.objects.get(pk=pk)
    if request.method == 'GET':
        form = AlumnoForm(instance=alumno)
    else:
        form = AlumnoForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            return redirect('listarAlumnos')
    return render(request, 'crearAlumno.html', {'form': form})


@login_required
def eliminarAlumno(request, pk):
    alumno = Alumno.objects.get(pk=pk)
    if request.method == 'POST':
        alumno.delete()
        return redirect('listarAlumnos')
    return render(request, 'eliminarAlumno.html', {'alumno': alumno})


# ==================== DOCENTES ====================
@login_required
def listarDocentes(request):
    docentes = Docente.objects.all()
    return render(request, 'listarDocentes.html', {'docentes': docentes})


@login_required
def crearDocente(request):
    if request.method == 'POST':
        form = DocenteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarDocentes')
    else:
        form = DocenteForm()
    return render(request, 'crearDocente.html', {'form': form})


@login_required
def editarDocente(request, pk):
    docente = Docente.objects.get(pk=pk)
    if request.method == 'GET':
        form = DocenteForm(instance=docente)
    else:
        form = DocenteForm(request.POST, instance=docente)
        if form.is_valid():
            form.save()
            return redirect('listarDocentes')
    return render(request, 'crearDocente.html', {'form': form})


@login_required
def eliminarDocente(request, pk):
    docente = Docente.objects.get(pk=pk)
    if request.method == 'POST':
        docente.delete()
        return redirect('listarDocentes')
    return render(request, 'eliminarDocente.html', {'docente': docente})