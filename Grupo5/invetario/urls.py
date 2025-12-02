# C:\Users\HP\Grupo5\invetario\urls.py

from django.urls import path
from . import views # <-- Importa las vistas locales

app_name = 'invetario' 

urlpatterns = [
    # Mapea /inventario/ a la función lista_equipos
    path('', views.lista_equipos, name='lista_equipos'),
    
    # Mapea /inventario/agregar/ a la función agregar_equipo
    path('agregar/', views.agregar_equipo, name='agregar_equipo'),
]