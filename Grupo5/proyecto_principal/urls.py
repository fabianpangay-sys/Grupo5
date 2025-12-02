# C:\Users\HP\Grupo5\proyecto_principal\urls.py

from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    # Rutas base de Django
    path('admin/', admin.site.urls),

    # Delega todas las URLs que empiecen con 'inventario/' a tu aplicación.
    path('inventario/', include('invetario.urls')),
]