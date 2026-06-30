from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Proveedor, Ingrediente, OrdenCompra, DetalleOrden
from .serializers import ProveedorSerializer, IngredienteSerializer, OrdenCompraSerializer, DetalleOrdenSerializer

class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer
    # Seguridad obligatoria: Solo usuarios logueados acceden
    permission_classes = [IsAuthenticated]

class IngredienteViewSet(viewsets.ModelViewSet):
    queryset = Ingrediente.objects.all()
    serializer_class = IngredienteSerializer
    permission_classes = [IsAuthenticated]

class OrdenCompraViewSet(viewsets.ModelViewSet):
    queryset = OrdenCompra.objects.all()
    serializer_class = OrdenCompraSerializer
    permission_classes = [IsAuthenticated]

    # Auditoría: Asigna automáticamente el usuario que hace la petición
    def perform_create(self, serializer):
        serializer.save(usuario_creador=self.request.user)

class DetalleOrdenViewSet(viewsets.ModelViewSet):
    queryset = DetalleOrden.objects.all()
    serializer_class = DetalleOrdenSerializer
    permission_classes = [IsAuthenticated]