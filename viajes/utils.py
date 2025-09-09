from .models import Viaje, Empleado

def proximo_empleado():
    empleados = list(Empleado.objects.all().order_by("id"))
    if not empleados:
        return None

    # Buscar el último viaje registrado
    ultimo_viaje = Viaje.objects.order_by("-id").first()

    if not ultimo_viaje:
        # Si no hay viajes todavía, le toca al primero
        return empleados[0]

    # Buscar índice del último empleado
    try:
        idx = empleados.index(ultimo_viaje.empleado)
    except ValueError:
        return empleados[0]

    # Rotar al siguiente empleado
    siguiente_idx = (idx + 1) % len(empleados)
    return empleados[siguiente_idx]
