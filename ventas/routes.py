from flask import render_template, request, redirect, url_for, flash
from . import ventas_bp
from models import db
from models.producto import Producto
from models.cliente import Cliente
from models.venta import Venta
from models.detalle_venta import DetalleVenta

@ventas_bp.route('/')
def lista_ventas():
    ventas = Venta.query.order_by(Venta.fecha.desc()).all()
    return render_template('ventas/lista.html', ventas=ventas)

@ventas_bp.route('/productos')
def lista_productos():
    productos = Producto.query.all()
    return render_template('ventas/lista_productos.html', productos=productos)

@ventas_bp.route('/productos/nuevo', methods=['GET','POST'])
def nuevo_producto():
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = float(request.form['precio'] or 0)
        stock = int(request.form['stock'] or 0)
        categoria = request.form.get('categoria','')
        p = Producto(nombre=nombre, precio=precio, stock=stock, categoria=categoria)
        db.session.add(p)
        db.session.commit()
        flash('Producto creado', 'success')
        return redirect(url_for('ventas.lista_productos'))
    return render_template('ventas/nuevo_producto.html')

@ventas_bp.route('/clientes')
def lista_clientes():
    clientes = Cliente.query.all()
    return render_template('ventas/lista_clientes.html', clientes=clientes)

@ventas_bp.route('/clientes/nuevo', methods=['GET','POST'])
def nuevo_cliente():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form.get('email','')
        telefono = request.form.get('telefono','')
        c = Cliente(nombre=nombre, email=email, telefono=telefono)
        db.session.add(c)
        db.session.commit()
        flash('Cliente creado', 'success')
        return redirect(url_for('ventas.lista_clientes'))
    return render_template('ventas/nuevo_cliente.html')

@ventas_bp.route('/nueva', methods=['GET','POST'])
def nueva_venta():
    productos = Producto.query.filter(Producto.stock>0).all()
    clientes = Cliente.query.all()
    if request.method == 'POST':
        id_cliente = request.form.get('cliente')
        ids_productos = request.form.getlist('producto')
        cantidades = request.form.getlist('cantidad')
        if not ids_productos:
            flash('Selecciona al menos un producto', 'warning')
            return redirect(url_for('ventas.nueva_venta'))

        venta = Venta(id_cliente=id_cliente, total=0)
        db.session.add(venta)
        db.session.commit()

        total = 0
        for i, idp in enumerate(ids_productos):
            prod = Producto.query.get(int(idp))
            cant = int(cantidades[i])
            if prod.stock < cant:
                flash(f'Stock insuficiente para {prod.nombre}', 'danger')
                db.session.delete(venta)
                db.session.commit()
                return redirect(url_for('ventas.nueva_venta'))
            subtotal = prod.precio * cant
            detalle = DetalleVenta(id_venta=venta.id, id_producto=prod.id, cantidad=cant, subtotal=subtotal)
            prod.stock -= cant
            db.session.add(detalle)
            total += subtotal
        venta.total = total
        db.session.commit()
        flash('Venta registrada', 'success')
        return redirect(url_for('ventas.lista_ventas'))

    return render_template('ventas/nueva.html', productos=productos, clientes=clientes)
