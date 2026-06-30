"""
URL configuration for inventario project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from stock import views
from rest_framework.authtoken import views as token_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # autenticacion
    path('', views.home, name='home'),
    path('registro/', views.registro, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),

    # proveedores
    path('proveedores/', views.lista_proveedores, name='lista_proveedores'),
    path('proveedores/nuevo/', views.agregar_proveedor, name='agregar_proveedor'),
    path('proveedores/editar/<int:id_proveedor>/', views.editar_proveedor, name='editar_proveedor'),
    path('proveedores/eliminar/<int:id_proveedor>/', views.eliminar_proveedor, name='eliminar_proveedor'),

    # ingredientes
    path('ingredientes/', views.lista_ingredientes, name='lista_ingredientes'),
    path('ingredientes/nuevo/', views.agregar_ingrediente, name='agregar_ingrediente'),
    path('ingredientes/editar/<int:id_ingrediente>/', views.editar_ingrediente, name='editar_ingrediente'),
    path('ingredientes/eliminar/<int:id_ingrediente>/', views.eliminar_ingrediente, name='eliminar_ingrediente'),

    # ordenes de compra
    path('ordenes/', views.lista_ordenes, name='lista_ordenes'),
    path('ordenes/nueva/', views.agregar_orden, name='agregar_orden'),
    path('ordenes/editar/<int:id_orden>/', views.editar_orden, name='editar_orden'),
    path('ordenes/eliminar/<int:id_orden>/', views.eliminar_orden, name='eliminar_orden'),
    path('ordenes/<int:id_orden>/', views.detalle_orden, name='detalle_orden'),

    # detalle de orden
    path('detalles/', views.lista_detalles, name='lista_detalles'),
    path('detalles/nuevo/', views.agregar_detalle, name='agregar_detalle'),
    path('detalles/editar/<int:id_detalle>/', views.editar_detalle, name='editar_detalle'),
    path('detalles/eliminar/<int:id_detalle>/', views.eliminar_detalle, name='eliminar_detalle'),

    path('admin/', admin.site.urls),
    # Endpoints de la API REST para el Backend separado
    path('api/', include('stock.urls')),
    # URL de seguridad para que el frontend pida tokens enviando usuario y contraseña
    path('api-token-auth/', token_views.obtain_auth_token),

    path('', views.home, name='home'),
    path('api-frontend/', views.api_frontend, name='api_frontend'), # Nueva URL para probar el JS
    path('registro/', views.registro, name='registro'),
]
