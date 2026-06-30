from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Proveedor, Ingrediente, OrdenCompra, DetalleOrden

# Serializer de Usuario (para auditoría y login)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

# Serializer de Proveedor
class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = '__all__'

# Serializer de Ingrediente
class IngredienteSerializer(serializers.ModelSerializer):
    necesita_reabastecimiento = serializers.BooleanField(read_only=True)

    class Meta:
        model = Ingrediente
        fields = '__all__'

# Serializer de Detalle de Orden
class DetalleOrdenSerializer(serializers.ModelSerializer):
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = DetalleOrden
        fields = '__all__'

# Serializer de Orden de Compra (Incluye sus detalles anidados opcionalmente)
class OrdenCompraSerializer(serializers.ModelSerializer):
    detalles = DetalleOrdenSerializer(many=True, read_only=True)

    class Meta:
        model = OrdenCompra
        fields = '__all__'