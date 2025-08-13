from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Postres

def listado_postres(request):
    postres = Postres.objects.all()
    return render(request, 'inicio.html', {'postres': postres})

def crear_postre(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        precio = request.POST['precio']
        existencia = request.POST['existencia']
        img_postre = request.FILES.get('img_postre')

        postre = Postres.objects.create(
            nombre=nombre,
            precio=precio,
            existencia=existencia,
            img_postre=img_postre
        )
        messages.success(request, 'Postre creado con éxito.')
        return redirect('listado_postres')
    return render(request, 'app_postres/crear_postre.html')

def detalle_postre(request, id):
    postre = get_object_or_404(Postres, id=id)
    return render(request, 'app_postres/detalle_postre.html', {'postre': postre})

def actualizar_postre(request, id):
    postre = get_object_or_404(Postres, id=id)
    if request.method == 'POST':
        postre.nombre = request.POST['nombre']
        postre.precio = request.POST['precio']
        postre.existencia = request.POST['existencia']
        if request.FILES.get('img_postre'):
            postre.img_postre = request.FILES['img_postre']
        postre.save()
        messages.success(request, 'Postre actualizado.')
        return redirect('listado_postres')
    return render(request, 'app_postres/actualizar_postre.html', {'postre': postre})

def eliminar_postre(request, id):
    postre = get_object_or_404(Postres, id=id)
    if request.method == 'POST':
        postre.delete()
        messages.success(request, 'Postre eliminado.')
        return redirect('listado_postres')
    return render(request, 'app_postres/eliminar_postre.html', {'postre': postre})