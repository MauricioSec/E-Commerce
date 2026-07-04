from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Producto, Orden, ItemOrden
from .carrito import Carrito

# C: Crear (Create)
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado exitosamente.')
            return redirect('lista_productos')
        else:
            messages.error(request, 'Error al crear el producto. Revisa los datos.')
    else:
        form = ProductoForm()
    return render(request, 'catalogo/formulario_producto.html', {'form': form, 'accion': 'Crear'})

# R: Leer/Listar (Read)
def lista_productos(request):
    productos = Producto.objects.all().order_by('-fecha_creacion')
    return render(request, 'catalogo/lista_productos.html', {'productos': productos})

# U: Actualizar/Editar (Update)
def editar_producto(request, id):
    # Regla funcional: "Al editar o eliminar, el producto debe existir." (get_object_or_404 maneja esto)
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado exitosamente.')
            return redirect('lista_productos')
        else:
            messages.error(request, 'Error al actualizar. Verifica que el precio sea mayor a 0.')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'catalogo/formulario_producto.html', {'form': form, 'accion': 'Editar'})

# D: Eliminar (Delete)
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado del catálogo.')
        return redirect('lista_productos')
    return render(request, 'catalogo/confirmar_eliminacion.html', {'producto': producto})

@login_required
def ver_carrito(request):
    """Muestra el carrito de compras activo del usuario."""
    orden, created = Orden.objects.get_or_create(usuario=request.user, completada=False)
    return render(request, 'catalogo/carrito.html', {'orden': orden})

@login_required
def agregar_al_carrito(request, producto_id):
    """Agrega un producto al carrito o incrementa su cantidad."""
    producto = get_object_or_404(Producto, id=producto_id)
    
    if producto.precio <= 0:
        messages.error(request, "Este producto no tiene un precio válido y no puede ser comprado.")
        return redirect('lista_productos')

    orden, created = Orden.objects.get_or_create(usuario=request.user, completada=False)
    
    item, item_created = ItemOrden.objects.get_or_create(
        orden=orden, 
        producto=producto,
        defaults={'precio_historico': producto.precio}
    )

    if not item_created:
        item.cantidad += 1
        item.save()
        
    messages.success(request, f"{producto.nombre} agregado al carrito.")
    return redirect('ver_carrito')

@login_required
def confirmar_compra(request):
    """Cierra la orden activa y simula la compra."""
    orden = get_object_or_404(Orden, usuario=request.user, completada=False)
    
    if not orden.items.exists():
        messages.warning(request, "No puedes confirmar una compra con un carrito vacío.")
        return redirect('ver_carrito')
        
    orden.completada = True
    orden.save()
    messages.success(request, "¡Compra confirmada exitosamente! Tu pedido está en proceso.")
    return redirect('lista_productos')

def agregar_al_carrito(request, producto_id):
    carrito = Carrito(request)
    producto = get_object_or_404(Producto, id=producto_id)
    carrito.agregar(producto=producto)
    messages.success(request, f"{producto.nombre} agregado al carrito.")
    return redirect('lista_productos') 

def restar_del_carrito(request, producto_id):
    carrito = Carrito(request)
    producto = get_object_or_404(Producto, id=producto_id)
    carrito.restar(producto=producto)
    return redirect('ver_carrito') 

def eliminar_del_carrito(request, producto_id):
    carrito = Carrito(request)
    producto = get_object_or_404(Producto, id=producto_id)
    carrito.eliminar(producto=producto)
    messages.warning(request, f"{producto.nombre} eliminado del carrito.")
    return redirect('ver_carrito')

def limpiar_carrito(request):
    carrito = Carrito(request)
    carrito.limpiar()
    messages.info(request, "El carrito ha sido vaciado.")
    return redirect('lista_productos')


def ver_carrito(request):
    carrito = Carrito(request)
    context = {
        'total_carrito': carrito.obtener_total()
    }
    return render(request, 'catalogo/carrito.html', context)

@login_required
def confirmar_compra(request):
    carrito = Carrito(request)

    if not carrito.carrito:
        messages.warning(request, "Tu carrito está vacío. Agrega productos antes de confirmar.")
        return redirect('lista_productos')

    try:
        with transaction.atomic():
            orden = Orden.objects.create(usuario=request.user)

            for key, item in carrito.carrito.items():
                producto = Producto.objects.get(id=item["producto_id"])
                
                ItemOrden.objects.create(
                    orden=orden,
                    producto=producto,
                    cantidad=item["cantidad"],
                    precio_historico=item["precio"] 
                )

                if producto.stock >= item["cantidad"]:
                    producto.stock -= item["cantidad"]
                    producto.save()

            carrito.limpiar()

            messages.success(request, f"¡Compra confirmada con éxito! Tu número de orden es #{orden.id}.")
            return redirect('lista_productos')
            
    except Exception as e:
        messages.error(request, "Hubo un error procesando tu orden. Intenta nuevamente.")
        return redirect('ver_carrito')