# E-Commerce MVP - Módulo 8 (Entrega Final)

Este proyecto es una plataforma de e-commerce desarrollada con Django. Implementa un sistema completo de catálogo con base de datos (ORM), autenticación basada en roles, carrito de compras temporal manejado mediante sesiones y procesamiento transaccional de órdenes con actualización de inventario.

**Repositorio Público:** https://github.com/MauricioSec/03_ecommerce

## Requisitos previos e Instalación

El proyecto está construido para ser ejecutado en un entorno virtual aislado.

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/MauricioSec/03_ecommerce](https://github.com/MauricioSec/03_ecommerce)
   cd 03_ecommerce

```

2. **Crear y activar el entorno virtual:**
```bash
# En entornos Windows (Git Bash/Mingw64):
python -m venv venv
source venv/Scripts/activate

```


3. **Instalar dependencias:**
```bash
pip install django

```



## Ejecución en Local

Una vez activado el entorno e instaladas las dependencias, el proyecto requiere la inicialización de la base de datos (SQLite por defecto).

1. **Aplicar migraciones:**
```bash
python manage.py makemigrations
python manage.py migrate

```


2. **Ejecutar el servidor de desarrollo:**
```bash
python manage.py runserver

```


El servidor se iniciará en `http://127.0.0.1:8000/`.

## Rutas Principales (Endpoints)

El flujo principal está dividido según la lógica de roles:

### Rutas Públicas y de Cliente (Flujo de compra)

* `/products/` : Catálogo principal de productos (Vista por defecto).
* `/login/` : Inicio de sesión de usuarios.
* `/logout/` : Cierre de sesión y redirección.
* `/carrito/` : Renderiza la vista del carrito de compras interactivo.
* `/carrito/agregar/<producto_id>/` : Agrega un producto a la sesión.
* `/carrito/restar/<producto_id>/` : Disminuye la cantidad de un ítem.
* `/carrito/eliminar/<producto_id>/` : Remueve el ítem de la sesión.
* `/carrito/limpiar/` : Vacía completamente la sesión del carrito.
* `/carrito/confirmar/` : Transacción atómica que procesa la compra, genera los registros, descuenta el stock y limpia la sesión.

### Administración de Catálogo (Acceso restringido a Staff/Superuser)

* `/admin/` : Panel de administración nativo de Django.
* `/products/create/` : Creación de nuevos productos.
* `/products/edit/<id>/` : Edición de un producto existente.
* `/products/delete/<id>/` : Eliminación de un producto de la base de datos.

## Credenciales de Prueba

Para revisar todas las vistas e interactuar con la lógica de roles, utilice las siguientes credenciales:

**1. Perfil Administrador (Gestión de inventario y catálogo):**

* **Usuario:** mauricio
* **Contraseña:** maury1234

**2. Perfil Cliente (Flujo de catálogo, carrito y checkout):**

* **Usuario:** cliente01
* **Contraseña:** maury1234
