from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, F
from .models import Proveedor, Ingrediente, OrdenCompra, DetalleOrden, ESTADOS_ORDEN
from .forms import ProveedorForm, IngredienteForm, OrdenCompraForm, DetalleOrdenForm, RegistroForm


def home(request):
    return render(request, 'home.html')


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registro.html', {'form': form})


def iniciar_sesion(request):
    if request.method == 'POST':
        user = request.POST['username']
        pwd = request.POST['password']
        usuario = authenticate(request, username=user, password=pwd)
        if usuario is not None:
            login(request, usuario)
            return redirect('home')
    return render(request, 'login.html')


def cerrar_sesion(request):
    logout(request)
    return redirect('login')


# ---------- PROVEEDOR ----------

@login_required
def lista_proveedores(request):
    proveedores = Proveedor.objects.all().order_by('nombre_empresa')
    return render(request, 'stock/proveedores/lista.html', {'proveedores': proveedores})


@login_required
def agregar_proveedor(request):
    if request.method == 'POST':
        form = ProveedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_proveedores')
    else:
        form = ProveedorForm()
    return render(request, 'stock/proveedores/form.html', {'form': form})


@login_required
def editar_proveedor(request, id_proveedor):
    proveedor = get_object_or_404(Proveedor, id=id_proveedor)
    if request.method == 'POST':
        form = ProveedorForm(request.POST, instance=proveedor)
        if form.is_valid():
            form.save()
            return redirect('lista_proveedores')
    else:
        form = ProveedorForm(instance=proveedor)
    return render(request, 'stock/proveedores/form.html', {'form': form})


@login_required
def eliminar_proveedor(request, id_proveedor):
    proveedor = get_object_or_404(Proveedor, id=id_proveedor)
    proveedor.delete()
    return redirect('lista_proveedores')


# ---------- INGREDIENTE ----------

@login_required
def lista_ingredientes(request):
    ingredientes = Ingrediente.objects.all().order_by('nombre_insumo')
    return render(request, 'stock/ingredientes/lista.html', {'ingredientes': ingredientes})


@login_required
def agregar_ingrediente(request):
    if request.method == 'POST':
        form = IngredienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_ingredientes')
    else:
        form = IngredienteForm()
    return render(request, 'stock/ingredientes/form.html', {'form': form})


@login_required
def editar_ingrediente(request, id_ingrediente):
    ingrediente = get_object_or_404(Ingrediente, id=id_ingrediente)
    if request.method == 'POST':
        form = IngredienteForm(request.POST, instance=ingrediente)
        if form.is_valid():
            form.save()
            return redirect('lista_ingredientes')
    else:
        form = IngredienteForm(instance=ingrediente)
    return render(request, 'stock/ingredientes/form.html', {'form': form})


@login_required
def eliminar_ingrediente(request, id_ingrediente):
    ingrediente = get_object_or_404(Ingrediente, id=id_ingrediente)
    ingrediente.delete()
    return redirect('lista_ingredientes')


# ---------- ORDEN COMPRA ----------

@login_required
def lista_ordenes(request):
    ordenes = OrdenCompra.objects.all().order_by('-id')
    return render(request, 'stock/ordenes/lista.html', {'ordenes': ordenes})


@login_required
def agregar_orden(request):
    if request.method == 'POST':
        form = OrdenCompraForm(request.POST)
        if form.is_valid():
            orden = form.save(commit=False)
            orden.usuario_creador = request.user
            orden.save()
            return redirect('lista_ordenes')
    else:
        form = OrdenCompraForm()
    return render(request, 'stock/ordenes/form.html', {'form': form})


@login_required
def editar_orden(request, id_orden):
    orden = get_object_or_404(OrdenCompra, id=id_orden)
    if request.method == 'POST':
        form = OrdenCompraForm(request.POST, instance=orden)
        if form.is_valid():
            form.save()
            return redirect('lista_ordenes')
    else:
        form = OrdenCompraForm(instance=orden)
    return render(request, 'stock/ordenes/form.html', {'form': form})


@login_required
def eliminar_orden(request, id_orden):
    orden = get_object_or_404(OrdenCompra, id=id_orden)
    orden.delete()
    return redirect('lista_ordenes')


@login_required
def detalle_orden(request, id_orden):
    orden = get_object_or_404(OrdenCompra, id=id_orden)
    detalles = orden.detalles.all()
    return render(request, 'stock/ordenes/detalle.html', {'orden': orden, 'detalles': detalles})


# ---------- DETALLE ORDEN ----------

@login_required
def lista_detalles(request):
    detalles = DetalleOrden.objects.all().order_by('-id')
    return render(request, 'stock/detalles/lista.html', {'detalles': detalles})


@login_required
def agregar_detalle(request):
    if request.method == 'POST':
        form = DetalleOrdenForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_detalles')
    else:
        form = DetalleOrdenForm()
    return render(request, 'stock/detalles/form.html', {'form': form})


@login_required
def editar_detalle(request, id_detalle):
    detalle = get_object_or_404(DetalleOrden, id=id_detalle)
    if request.method == 'POST':
        form = DetalleOrdenForm(request.POST, instance=detalle)
        if form.is_valid():
            form.save()
            return redirect('lista_detalles')
    else:
        form = DetalleOrdenForm(instance=detalle)
    return render(request, 'stock/detalles/form.html', {'form': form})


@login_required
def eliminar_detalle(request, id_detalle):
    detalle = get_object_or_404(DetalleOrden, id=id_detalle)
    detalle.delete()
    return redirect('lista_detalles')


# ---------- DASHBOARD ----------

@login_required
def dashboard(request):
    total_proveedores = Proveedor.objects.count()
    total_ingredientes = Ingrediente.objects.count()
    ingredientes_bajo_stock = Ingrediente.objects.filter(stock_actual__lte=F('stock_minimo')).count()
    total_ordenes = OrdenCompra.objects.count()
    ordenes_pendientes = OrdenCompra.objects.filter(estado_orden='pendiente').count()
    ordenes_recibidas = OrdenCompra.objects.filter(estado_orden='recibida').count()
    gasto_total = OrdenCompra.objects.aggregate(total=Sum('costo_total'))['total'] or 0

    ingredientes_criticos = Ingrediente.objects.filter(
        stock_actual__lte=F('stock_minimo')
    ).order_by('stock_actual')[:5]

    context = {
        'total_proveedores': total_proveedores,
        'total_ingredientes': total_ingredientes,
        'ingredientes_bajo_stock': ingredientes_bajo_stock,
        'total_ordenes': total_ordenes,
        'ordenes_pendientes': ordenes_pendientes,
        'ordenes_recibidas': ordenes_recibidas,
        'gasto_total': gasto_total,
        'ingredientes_criticos': ingredientes_criticos,
    }
    return render(request, 'dashboard.html', context)

@login_required
def api_frontend(request):
    return render(request, 'api_frontend.html')