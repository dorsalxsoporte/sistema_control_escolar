from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from catalogos.models import Carrera, Plan, Materia, Aula
from catalogos.forms import CarreraForm, PlanForm, MateriaForm, AulaForm


@login_required
def homeCatalogos(request):
    return render(request, 'homeCatalogos.html')


# ==================== CARRERAS ====================
@login_required
def listarCarreras(request):
    carreras = Carrera.objects.all()
    data = {'carreras': carreras}
    return render(request, 'listarCarreras.html', data)


@login_required
def crearCarreras(request):
    if request.method == 'POST':
        form = CarreraForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarCarreras')
    else:
        form = CarreraForm()
    return render(request, 'crearCarrera.html', {'form': form})


@login_required
def editarCarreras(request, pk):
    carrera = Carrera.objects.get(pk=pk)
    if request.method == 'GET':
        form = CarreraForm(instance=carrera)
    else:
        form = CarreraForm(request.POST, instance=carrera)
        if form.is_valid():
            form.save()
            return redirect('listarCarreras')
    return render(request, 'crearCarrera.html', {'form': form})


@login_required
def eliminarCarreras(request, pk):
    carrera = Carrera.objects.get(pk=pk)
    if request.method == 'POST':
        carrera.delete()
        return redirect('listarCarreras')
    return render(request, 'eliminarCarreras.html', {'carrera': carrera})


# ==================== PLANES DE ESTUDIO ====================
@login_required
def listarPlanes(request):
    planes = Plan.objects.all()
    data = {'planes': planes}
    return render(request, 'listarPlanes.html', data)


@login_required
def crearPlanes(request):
    if request.method == 'POST':
        form = PlanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarPlanes')
    else:
        form = PlanForm()
    return render(request, 'crearPlan.html', {'form': form})


@login_required
def editarPlanes(request, pk):
    plan = Plan.objects.get(pk=pk)
    if request.method == 'GET':
        form = PlanForm(instance=plan)
    else:
        form = PlanForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            return redirect('listarPlanes')
    return render(request, 'crearPlan.html', {'form': form})


@login_required
def eliminarPlanes(request, pk):
    plan = Plan.objects.get(pk=pk)
    if request.method == 'POST':
        plan.delete()
        return redirect('listarPlanes')
    return render(request, 'eliminarPlanes.html', {'plan': plan})


# ==================== MATERIAS ====================
@login_required
def listarMaterias(request):
    materias = Materia.objects.all()
    data = {'materias': materias}
    return render(request, 'listarMaterias.html', data)


@login_required
def crearMaterias(request):
    if request.method == 'POST':
        form = MateriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarMaterias')
    else:
        form = MateriaForm()
    return render(request, 'crearMateria.html', {'form': form})


@login_required
def editarMaterias(request, pk):
    materia = Materia.objects.get(pk=pk)
    if request.method == 'GET':
        form = MateriaForm(instance=materia)
    else:
        form = MateriaForm(request.POST, instance=materia)
        if form.is_valid():
            form.save()
            return redirect('listarMaterias')
    return render(request, 'crearMateria.html', {'form': form})


@login_required
def eliminarMaterias(request, pk):
    materia = Materia.objects.get(pk=pk)
    if request.method == 'POST':
        materia.delete()
        return redirect('listarMaterias')
    return render(request, 'eliminarMaterias.html', {'materia': materia})


# ==================== AULAS ====================
@login_required
def listarAulas(request):
    aulas = Aula.objects.all()
    data = {'aulas': aulas}
    return render(request, 'listarAulas.html', data)


@login_required
def crearAulas(request):
    if request.method == 'POST':
        form = AulaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarAulas')
    else:
        form = AulaForm()
    return render(request, 'crearAula.html', {'form': form})


@login_required
def editarAulas(request, pk):
    aula = Aula.objects.get(pk=pk)
    if request.method == 'GET':
        form = AulaForm(instance=aula)
    else:
        form = AulaForm(request.POST, instance=aula)
        if form.is_valid():
            form.save()
            return redirect('listarAulas')
    return render(request, 'crearAula.html', {'form': form})


@login_required
def eliminarAulas(request, pk):
    aula = Aula.objects.get(pk=pk)
    if request.method == 'POST':
        aula.delete()
        return redirect('listarAulas')
    return render(request, 'eliminarAulas.html', {'aula': aula})