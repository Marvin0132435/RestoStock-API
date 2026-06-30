from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import ProveedorViewSet, IngredienteViewSet, OrdenCompraViewSet, DetalleOrdenViewSet

router = DefaultRouter()
router.register(r'proveedores', ProveedorViewSet)
router.register(r'ingredientes', IngredienteViewSet)
router.register(r'ordenes', OrdenCompraViewSet)
router.register(r'detalles', DetalleOrdenViewSet)

urlpatterns = [
    # Esto genera todas las combinaciones de URLs de forma automática en formato JSON
    path('', include(router.urls)),
]