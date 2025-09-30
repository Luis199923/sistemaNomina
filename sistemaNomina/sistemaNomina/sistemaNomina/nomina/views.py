from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado, Nomina, NominaDetalle
from .forms import EmpleadoForm, NominaForm, NominaDetalleForm
from datetime import date

# ---------- HOME ----------
def home(request):
    ultima_nomina = Nomina.objects.last()
    detalles = NominaDetalle.objects.filter(nomina=ultima_nomina) if ultima_nomina else []
    total_empleados = Empleado.objects.count()
    total_nominas = Nomina.objects.count()

    return render(request, 'nomina/home.html', {
        'ultima_nomina': ultima_nomina,
        'detalles': detalles,
        'total_empleados': total_empleados,
        'total_nominas': total_nominas,
    })

# ---------- EMPLEADOS ----------
def empleado_list(request):
    empleados = Empleado.objects.all().order_by('nombre')
    # La plantilla debe iterar con {% for e in object_list %}
    return render(request, 'nomina/empleado_list.html', {'object_list': empleados})

def empleado_create(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('empleado_list')
    else:
        form = EmpleadoForm()
    return render(request, 'nomina/empleado_form.html', {'form': form})

def empleado_update(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            return redirect('empleado_list')
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'nomina/empleado_form.html', {'form': form})

def empleado_delete(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        return redirect('empleado_list')
    return render(request, 'nomina/empleado_delete.html', {'empleado': empleado})

# ---------- NÓMINAS ----------
def nomina_list(request):
    nominas = Nomina.objects.all().order_by('-aniomes')
    # El template de lista de nóminas usa {% for n in object_list %}
    return render(request, 'nomina/nomina_list.html', {'object_list': nominas})

def nomina_create(request):
    if request.method == 'POST':
        form = NominaForm(request.POST)
        if form.is_valid():
            nomina = form.save()
            return redirect('nomina_detail', pk=nomina.pk)
    else:
        hoy = date.today()
        form = NominaForm(initial={'aniomes': f'{hoy.year}{hoy.month:02d}'})
    return render(request, 'nomina/nomina_form.html', {'form': form})

def nomina_detail(request, pk):
    nomina = get_object_or_404(Nomina, pk=pk)
    detalles = NominaDetalle.objects.filter(nomina=nomina).select_related('empleado')

    if request.method == 'POST':
        form = NominaDetalleForm(request.POST)
        if form.is_valid():
            detalle = form.save(commit=False)
            detalle.nomina = nomina
            detalle.save()
            return redirect('nomina_detail', pk=nomina.pk)
    else:
        form = NominaDetalleForm(initial={'bono': 0.00, 'prestamo': 0.00})

    return render(request, 'nomina/nomina_detail.html', {
        'nomina': nomina,
        'detalles': detalles,
        'form': form,  # el template espera 'form'
    })

def nomina_delete(request, pk):
    nomina = get_object_or_404(Nomina, pk=pk)
    if request.method == 'POST':
        nomina.delete()
        return redirect('nomina_list')
    return render(request, 'nomina/nomina_delete.html', {'nomina': nomina})
