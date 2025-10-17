# frontend/productos/views.py
import requests
from django.shortcuts import render, redirect
from django.http import HttpResponse

BASE_API_URL = 'http://127.0.0.1:5000/api/productos'

def listar_productos(request):
    try:
        response = requests.get(BASE_API_URL, timeout=5)
        response.raise_for_status()
        productos = response.json()
    except requests.exceptions.RequestException as e:
        return render(request, 'productos/list.html', {
            'productos': [],
            'error': f'No se pudo conectar con la API: {str(e)}'
        })
    return render(request, 'productos/list.html', {'productos': productos})

def detalle_producto(request, producto_id):
    try:
        response = requests.get(f"{BASE_API_URL}/{producto_id}", timeout=5)
        response.raise_for_status()
        producto = response.json()
    except requests.exceptions.RequestException:
        return render(request, 'productos/detail.html', {'error': 'Producto no encontrado'})
    return render(request, 'productos/detail.html', {'producto': producto})

def crear_producto(request):
    if request.method == 'POST':
        data = {
            'nombre': request.POST.get('nombre'),
            'categoria': request.POST.get('categoria'),
            'descripcion': request.POST.get('descripcion'),
            'precio': float(request.POST.get('precio')),
            'cantidad_en_stock': int(request.POST.get('cantidad_en_stock')),
            'fecha_vencimiento': request.POST.get('fecha_vencimiento', '')
        }
        try:
            response = requests.post(BASE_API_URL, json=data, timeout=5)
            response.raise_for_status()
            return redirect('listar_productos')
        except requests.exceptions.RequestException as e:
            return render(request, 'productos/create.html', {
                'error': f'Error al crear el producto: {str(e)}'
            })
    return render(request, 'productos/create.html')

def actualizar_producto(request, producto_id):
    try:
        response = requests.get(f"{BASE_API_URL}/{producto_id}", timeout=5)
        response.raise_for_status()
        producto = response.json()
    except requests.exceptions.RequestException:
        return render(request, 'productos/update.html', {'error': 'Producto no encontrado'})

    if request.method == 'POST':
        data = {
            'nombre': request.POST.get('nombre', producto['nombre']),
            'categoria': request.POST.get('categoria', producto['categoria']),
            'descripcion': request.POST.get('descripcion', producto['descripcion']),
            'precio': float(request.POST.get('precio', producto['precio'])),
            'cantidad_en_stock': int(request.POST.get('cantidad_en_stock', producto['cantidad_en_stock'])),
            'fecha_vencimiento': request.POST.get('fecha_vencimiento', producto['fecha_vencimiento'])
        }
        try:
            response = requests.put(f"{BASE_API_URL}/{producto_id}", json=data, timeout=5)
            response.raise_for_status()
            return redirect('detalle_producto', producto_id=producto_id)
        except requests.exceptions.RequestException as e:
            return render(request, 'productos/update.html', {
                'producto': producto,
                'error': f'Error al actualizar: {str(e)}'
            })
    return render(request, 'productos/update.html', {'producto': producto})

def eliminar_producto(request, producto_id):
    try:
        requests.delete(f"{BASE_API_URL}/{producto_id}", timeout=5)
    except requests.exceptions.RequestException:
        pass  # Ignorar error al eliminar
    return redirect('listar_productos')