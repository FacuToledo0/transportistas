from django.db import models
from django.core.exceptions import ValidationError


class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    dni = models.CharField(max_length=20, unique=True)
    puesto = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Puerto(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']  # siempre ordenados alfabéticamente

    def __str__(self):
        return self.nombre


class Viaje(models.Model):
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    puerto_origen = models.ForeignKey(Puerto, on_delete=models.CASCADE, related_name="viajes_origen")
    puerto_destino = models.ForeignKey(Puerto, on_delete=models.CASCADE, related_name="viajes_destino")
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def clean(self):
        # Validar fechas
        if self.fecha_fin < self.fecha_inicio:
            raise ValidationError("La fecha de fin no puede ser anterior a la fecha de inicio.")

        # Validar que los puertos no sean iguales
        if self.puerto_origen == self.puerto_destino:
            raise ValidationError("El puerto de origen y destino no pueden ser iguales.")

    def __str__(self):
        return f"{self.empleado} - {self.puerto_origen} a {self.puerto_destino}"
