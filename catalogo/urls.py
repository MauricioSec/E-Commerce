from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Rutas de productos
    path('', views.lista_productos, name='home'),
    path('products/', views.lista_productos, name='lista_productos'),
    path('products/create/', views.crear_producto, name='crear_producto'),
    path('products/edit/<int:id>/', views.editar_producto, name='editar_producto'),
    path('products/delete/<int:id>/', views.eliminar_producto, name='eliminar_producto'),
    
    # Rutas del Carrito
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('carrito/agregar/<int:producto_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/restar/<int:producto_id>/', views.restar_del_carrito, name='restar_del_carrito'),
    path('carrito/eliminar/<int:producto_id>/', views.eliminar_del_carrito, name='eliminar_del_carrito'),
    path('carrito/limpiar/', views.limpiar_carrito, name='limpiar_carrito'),
    path('carrito/confirmar/', views.confirmar_compra, name='confirmar_compra'),
    
    # Rutas de Autenticación
    path('login/', auth_views.LoginView.as_view(template_name='catalogo/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='lista_productos'), name='logout'),
]