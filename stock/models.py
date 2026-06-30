from django.db import models
from django.contrib.auth.models import User


class Proveedor(models.Model):
    nombre_empresa = models.CharField(max_length=150)
    nit_rut = models.CharField(max_length=30)
    nombre_contacto = models.CharField(max_length=100)
    telefono_fijo = models.CharField(max_length=20)
    celular = models.CharField(max_length=20)
    correo = models.EmailField()
    direccion_fiscal = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=80)
    tiempo_entrega_dias = models.PositiveIntegerField()

    def __str__(self):
        return self.nombre_empresa


CATEGORIAS_INGREDIENTE = (
    ('carnes', 'Carnes'),
    ('lacteos', 'Lacteos'),
    ('verduras', 'Verduras'),
    ('granos', 'Granos'),
    ('condimentos', 'Condimentos'),
    ('otros', 'Otros'),
)

UNIDADES_MEDIDA = (
    ('g', 'Gramos'),
    ('kg', 'Kilogramos'),
    ('l', 'Litros'),
    ('ml', 'Mililitros'),
    ('unidad', 'Unidades'),
)

UBICACIONES_ALMACEN = (
    ('nevera', 'Nevera'),
    ('congelador', 'Congelador'),
    ('alacena', 'Alacena'),
)


class Ingrediente(models.Model):
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)
    nombre_insumo = models.CharField(max_length=120)
    stock_actual = models.DecimalField(max_digits=10, decimal_places=2)
    stock_minimo = models.DecimalField(max_digits=10, decimal_places=2)
    stock_maximo = models.DecimalField(max_digits=10, decimal_places=2)
    unidad_medida = models.CharField(max_length=10, choices=UNIDADES_MEDIDA)
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS_INGREDIENTE)
    ubicacion_almacen = models.CharField(max_length=20, choices=UBICACIONES_ALMACEN)
    fecha_vencimiento = models.DateField()

    def __str__(self):
        return self.nombre_insumo

    @property
    def necesita_reabastecimiento(self):
        return self.stock_actual <= self.stock_minimo


ESTADOS_ORDEN = (
    ('pendiente', 'Pendiente'),
    ('enviada', 'Enviada'),
    ('recibida', 'Recibida'),
    ('cancelada', 'Cancelada'),
)

METODOS_ENVIO = (
    ('domicilio', 'Domicilio'),
    ('recoger', 'Recoger en sitio'),
    ('transportadora', 'Transportadora'),
)


class OrdenCompra(models.Model):
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_entrega = models.DateField()
    costo_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    estado_orden = models.CharField(max_length=20, choices=ESTADOS_ORDEN, default='pendiente')
    metodo_envio = models.CharField(max_length=20, choices=METODOS_ENVIO)
    notas_pedido = models.TextField(blank=True)
    usuario_creador = models.ForeignKey(User, on_delete=models.CASCADE)
    factura_adjunta_url = models.URLField(blank=True)

    def __str__(self):
        return f"Orden #{self.id} - {self.proveedor.nombre_empresa}"


CONTROL_CALIDAD = (
    ('aprobado', 'Aprobado'),
    ('fallido', 'Fallido'),
    ('pendiente', 'Pendiente'),
)


class DetalleOrden(models.Model):
    orden_compra = models.ForeignKey(OrdenCompra, on_delete=models.CASCADE, related_name='detalles')
    ingrediente = models.ForeignKey(Ingrediente, on_delete=models.CASCADE)
    cantidad_solicitada = models.DecimalField(max_digits=10, decimal_places=2)
    precio_pactado = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad_recibida = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    cantidad_rechazada = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    motivo_rechazo = models.CharField(max_length=200, blank=True)
    lote_asignado = models.CharField(max_length=50, blank=True)
    control_calidad = models.CharField(max_length=20, choices=CONTROL_CALIDAD, default='pendiente')

    def __str__(self):
        return f"{self.ingrediente.nombre_insumo} (Orden #{self.orden_compra.id})"

    @property
    def subtotal(self):
        return self.cantidad_solicitada * self.precio_pactado