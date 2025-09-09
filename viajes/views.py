from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count
import datetime

from .models import Viaje, Empleado
from .forms import EmpleadoForm, ViajeForm
from .utils import proximo_empleado   # 👈 función que hicimos en utils.py


# LISTADO DE VIAJES
def lista_viajes(request):
    viajes = Viaje.objects.all()
    return render(request, 'viajes/lista_viajes.html', {'viajes': viajes})


# CREAR VIAJE (con recomendación de empleado)
def nuevo_viaje(request):
    sugerido = proximo_empleado()
    if request.method == 'POST':
        form = ViajeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "El viaje fue creado correctamente.")
            return redirect('lista_viajes')
        else:
            messages.error(request, "Corrige los errores antes de continuar.")
    else:
        form = ViajeForm()
    return render(request, 'viajes/nuevo_viaje.html', {
        'form': form,
        'sugerido': sugerido
    })


# LISTADO DE EMPLEADOS
def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'viajes/lista_empleados.html', {'empleados': empleados})


# CREAR EMPLEADO
def nuevo_empleado(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_empleados')
    else:
        form = EmpleadoForm()
    return render(request, 'viajes/nuevo_empleado.html', {'form': form})


# ESTADÍSTICAS
def estadisticas(request):
    hoy = datetime.date.today()
    mes = hoy.month
    anio = hoy.year

    viajes_mes = Viaje.objects.filter(fecha_inicio__month=mes).count()
    viajes_anio = Viaje.objects.filter(fecha_inicio__year=anio).count()

    viajes_por_empleado = Viaje.objects.values(
        'empleado__nombre', 'empleado__apellido'
    ).annotate(total=Count('id'))

    return render(request, 'viajes/estadisticas.html', {
        'viajes_mes': viajes_mes,
        'viajes_anio': viajes_anio,
        'viajes_por_empleado': viajes_por_empleado
    })


# CUADRO DE VIAJES ESTILO PLANILLA
def cuadro_viajes(request):
    empleados = Empleado.objects.all().order_by("id")
    viajes = Viaje.objects.all().order_by("fecha_inicio")

    data = {empleado: [] for empleado in empleados}
    for viaje in viajes:
        data[viaje.empleado].append(viaje)

    return render(request, "viajes/cuadro.html", {
        "empleados": empleados,
        "data": data,
        "today": datetime.date.today(),   # 👈 importante para colorear
    })