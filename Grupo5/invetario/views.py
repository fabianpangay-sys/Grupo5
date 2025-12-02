# C:\Users\HP\Grupo5\invetario\views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import EquipoInventario
from .forms import EquipoInventarioForm # <-- ¡IMPORTANTE! Asegúrate de tener forms.py
from django.contrib.auth.decorators import login_required


# --- 1. Vista para Listar Equipos ---
@login_required 
def lista_equipos(request):
    """
    Obtiene todos los equipos del inventario y los muestra en una lista.
    """
    equipos = EquipoInventario.objects.all().order_by('numero_inventario')
    
    contexto = {
        'equipos': equipos,
        'titulo': 'Inventario General de Equipos'
    }
    
    return render(request, 'invetario/lista_equipos.html', contexto)


# --- 2. Vista para Agregar Equipos (La que faltaba) ---
@login_required 
def agregar_equipo(request):
    """
    Permite agregar un nuevo equipo al inventario.
    """
    # Si la solicitud es POST (se envió el formulario)
    if request.method == 'POST':
        form = EquipoInventarioForm(request.POST)
        if form.is_valid():
            equipo = form.save(commit=False) # No guarda aún
            
            # Asigna al usuario logueado como responsable del registro
            equipo.usuario_registro = request.user 
            equipo.save() # Guarda en la base de datos
            
            # Redirige a la lista de equipos después de guardar
            return redirect('invetario:lista_equipos') 
    
    # Si la solicitud es GET (solo carga la página)
    else:
        form = EquipoInventarioForm()
        
    contexto = {
        'form': form,
        'titulo': 'Agregar Nuevo Equipo'
    }
    
    return render(request, 'invetario/agregar_equipo.html', contexto)