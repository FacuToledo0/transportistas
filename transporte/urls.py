from django.contrib import admin
from django.urls import path
from viajes import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.lista_viajes, name='lista_viajes'),
    path('empleados/', views.lista_empleados, name='lista_empleados'),
    path('empleados/nuevo/', views.nuevo_empleado, name='nuevo_empleado'),
    path('viajes/', views.lista_viajes, name='lista_viajes'),
    path('viajes/nuevo/', views.nuevo_viaje, name='nuevo_viaje'),
    path('estadisticas/', views.estadisticas, name='estadisticas'),
    path("viajes/cuadro/", views.cuadro_viajes, name="cuadro_viajes"),
]
