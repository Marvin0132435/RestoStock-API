from django import forms
from .models import Proveedor, Ingrediente, OrdenCompra, DetalleOrden
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = '__all__'
        widgets = {
            'nombre_empresa': forms.TextInput(attrs={'class': 'form-control'}),
            'nit_rut': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre_contacto': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono_fijo': forms.TextInput(attrs={'class': 'form-control'}),
            'celular': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'direccion_fiscal': forms.TextInput(attrs={'class': 'form-control'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'tiempo_entrega_dias': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class IngredienteForm(forms.ModelForm):
    class Meta:
        model = Ingrediente
        fields = '__all__'
        widgets = {
            'proveedor': forms.Select(attrs={'class': 'form-select'}),
            'nombre_insumo': forms.TextInput(attrs={'class': 'form-control'}),
            'stock_actual': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock_minimo': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock_maximo': forms.NumberInput(attrs={'class': 'form-control'}),
            'unidad_medida': forms.Select(attrs={'class': 'form-select'}),
            'costo_unitario': forms.NumberInput(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'ubicacion_almacen': forms.Select(attrs={'class': 'form-select'}),
            'fecha_vencimiento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }


class OrdenCompraForm(forms.ModelForm):
    class Meta:
        model = OrdenCompra
        exclude = ['usuario_creador', 'fecha_creacion']
        widgets = {
            'proveedor': forms.Select(attrs={'class': 'form-select'}),
            'fecha_entrega': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'costo_total': forms.NumberInput(attrs={'class': 'form-control'}),
            'estado_orden': forms.Select(attrs={'class': 'form-select'}),
            'metodo_envio': forms.Select(attrs={'class': 'form-select'}),
            'notas_pedido': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'factura_adjunta_url': forms.URLInput(attrs={'class': 'form-control'}),
        }


class DetalleOrdenForm(forms.ModelForm):
    class Meta:
        model = DetalleOrden
        fields = '__all__'
        widgets = {
            'orden_compra': forms.Select(attrs={'class': 'form-select'}),
            'ingrediente': forms.Select(attrs={'class': 'form-select'}),
            'cantidad_solicitada': forms.NumberInput(attrs={'class': 'form-control'}),
            'precio_pactado': forms.NumberInput(attrs={'class': 'form-control'}),
            'cantidad_recibida': forms.NumberInput(attrs={'class': 'form-control'}),
            'cantidad_rechazada': forms.NumberInput(attrs={'class': 'form-control'}),
            'motivo_rechazo': forms.TextInput(attrs={'class': 'form-control'}),
            'lote_asignado': forms.TextInput(attrs={'class': 'form-control'}),
            'control_calidad': forms.Select(attrs={'class': 'form-select'}),
        }


class RegistroForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']