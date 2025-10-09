#Se importan librerias necesarias
from datetime import datetime
from flask import Flask, request, render_template, redirect, url_for,flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config.from_pyfile('config.py')

from models import db, Sucursal, Repartidor, Paquete, Transporte

#FUNCIONALIDAD 1

# Método mostrar_sucursales: Este método se activa cuando la ruta es '/'.
# Se encarga de emitir un listado con las sucursales cargadas en la base de datos,
# ordenadas por el número de sucursal. Además, extrae el id de la sucursal cuando esta es seleccionada.
@app.route('/', methods=['GET', 'POST'])
def mostrar_sucursales():
    if request.method == 'POST':
        sucursal_id = request.form['sucursal_id']
        return redirect(url_for('despachante', sucursal_id=sucursal_id))
    else:
        sucursales = Sucursal.query.order_by(Sucursal.numero).all()
        return render_template('inicio.html', sucursales=sucursales)


# Metodo despachante: Este metodo se activa cuando la ruta es '/despachante'.
# Se encarga de mostrar las funcionalidades del despachante para la sucursal seleccionada.
@app.route('/despachante', methods=['GET', 'POST'])
def despachante():
    if request.method == 'POST':
        sucursal_id = request.form['sucursal_id']
        return render_template('despachante.html', sucursal_id=sucursal_id)
    
    elif request.method == 'GET':
        sucursal_id = request.args.get('sucursal_id')
        sucursal = Sucursal.query.filter_by(id=sucursal_id).first()
        if sucursal:
            return render_template('despachante.html', sucursal_numero=sucursal.numero, sucursal_provincia=sucursal.provincia, sucursal_localidad=sucursal.localidad, sucursal_id=sucursal.id)
    return redirect(url_for('mostrar_sucursales'))

# FUNCIONALIDAD 2

# Metodo registrar_paquete: este mismo se activa cuando la ruta es '/registrar_paquete'
# En este metodo el despachante hace el registro de un paquete, teniendo como sucursal receptora a la sucursal que selecciono en la FUNCIONALIDAD 1.
# Se obtiene desde un formulario el peso, nombre del destinatario y direccion del mismo. Ademas se le da un valor 0 al id del transporte y al id del repartidor.
# El numero de envio se coloca de forma automatica, obteniendo el numero de envio mas alto registrado en la base de datos y sumandole 20.
@app.route('/registrar_paquete', methods=['GET', 'POST'])
def registrar_paquete():
    sucursales = Sucursal.query.order_by(Sucursal.numero).all()
    if request.method == 'POST':
        numeroenvio = db.session.query(db.func.max(Paquete.numeroenvio)).scalar()
        if numeroenvio is None:
            numeroenvio = 0
        else:
            numeroenvio += 20
        peso = request.form['peso']
        nomdestinatario = request.form['nomdestinatario']
        dirdestinatario = request.form['dirdestinatario']
        sucursal_id = request.args.get('sucursal_id')
        idtransporte = 0
        idrepartidor = 0
        if not nomdestinatario or not dirdestinatario:
            flash('Todos los campos deben ser completados')
            return render_template('registrar_paquete.html', sucursales=sucursales)
        try:
            peso_num = float(peso)
        except ValueError:
            flash("El peso debe ser un valor numérico.")
            return render_template('registrar_paquete.html', sucursales=sucursales, sucursal_id=sucursal_id)
        paquete = Paquete(numeroenvio=numeroenvio, peso=peso, nomdestinatario=nomdestinatario, dirdestinatario=dirdestinatario, idsucursal=sucursal_id, idtransporte=idtransporte, idrepartidor=idrepartidor)
        db.session.add(paquete)
        db.session.commit()
        flash('Registro exitoso', 'success')
        return redirect(url_for('despachante', sucursal_id=sucursal_id))
    else:
        sucursal_id = request.args.get('sucursal_id')
        return render_template('registrar_paquete.html', sucursales=sucursales, sucursal_id=sucursal_id)

# FUNCIONALIDAD 3

# Metodo registrar_salida_transporte: este metodo se activa cuando la ruta es '/registrar_salida_transporte'.
# El mismo se encarga de mostrar un listado de sucursales y los paquetes que tienen como destino a cada una de las sucursales.
# Al seleccionar una sucursal, se muestra un listado de paquetes con el numero de envio y direccion del destinatario.
# Estos paquetes seleccionados se guardan en una lista, para luegos asignarles a cada uno el id de transporte correspondiente.

@app.route('/registrar_salida_transporte', methods=['GET', 'POST'])
def registrar_salida_transporte():
    sucursales = Sucursal.query.order_by(Sucursal.numero).all()
    if request.method == 'POST':
        idsucursal = request.form.get('idsucursal')
        paquetes_ids = request.form.getlist('paquetes_ids')
        if not idsucursal or not paquetes_ids:
            error = "Debe seleccionar una sucursal y al menos un paquete."
            paquetes = []
            if idsucursal:
                paquetes = Paquete.query.filter_by(entregado=False, idrepartidor=0, idtransporte=0, idsucursal=idsucursal).all()
            return render_template('registrar_salida_transporte.html', sucursales=sucursales, paquetes=paquetes, error=error, selected_sucursal=int(idsucursal) if idsucursal else None)

        numerotransporte = db.session.query(db.func.max(Transporte.numerotransporte)).scalar()
        if numerotransporte is None: 
            numerotransporte = 0 
        else: 
            numerotransporte += 1

        transporte = Transporte(fechahorasalida=datetime.now(), idsucursal=idsucursal, numerotransporte=numerotransporte)
        db.session.add(transporte)
        db.session.commit()

        for paquete_id in paquetes_ids:
            paquete = Paquete.query.get(paquete_id)
            paquete.idtransporte = transporte.id

        try:
            db.session.commit()
            flash('El transporte de los paquetes ha sido registrado exitosamente.', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error al registrar el transporte: ' + str(e), 'error')

        return redirect(url_for('registrar_salida_transporte'))

    else:
        idsucursal = request.args.get('idsucursal') or request.form.get('idsucursal')
        sucursal_actual = request.args.get('sucursal_actual') or request.form.get('sucursal_actual')
        paquetes = []
        if idsucursal:
            paquetes = Paquete.query.filter_by(entregado=False, idrepartidor=0, idtransporte=0, idsucursal=idsucursal).all()

        return render_template('registrar_salida_transporte.html', sucursales=sucursales, paquetes=paquetes, selected_sucursal=int(idsucursal) if idsucursal else None)


# FUNCIONALIDAD 4

# Metodo registrar_llegada_transporte: el mismo se activa cuando la ruta es '/registrar_llegada_transporte'
# Al despachante se le muestra un listado de transportes con destino a la sucursal seleccionada.
@app.route('/registrar_llegada_transporte', methods=['GET', 'POST'])
def registrar_llegada_transporte():
    try:
        idsucursal = request.args.get('sucursal_id')
        transportes = Transporte.query.filter_by(fechahorallegada=None, idsucursal=idsucursal).all()
        if request.method == 'POST':
            transporte_ids = request.form.getlist('transporte_ids')
            for transporte_id in transporte_ids:
                transporte = Transporte.query.get(transporte_id)
                if transporte:
                    transporte.fechahorallegada = datetime.now()
            db.session.commit()
            flash('La llegada del transporte ha sido registrada exitosamente.', 'success')
            return redirect(url_for('registrar_llegada_transporte', sucursal_actual_id=idsucursal))
        elif request.method== 'GET':
            return render_template('registrar_llegada_transporte.html', transportes=transportes, sucursal_actual_id=idsucursal)
        
    except Exception as e:
        flash('Error al registrar la llegada del transporte: ' + str(e), 'error')
        return render_template('registrar_llegada_transporte.html', transportes=[], sucursal_actual_id=idsucursal)

# FUNCIONALIDAD 5

# Metodo asignar_paquetes: este metodo de activa cuando la ruta es '/asignar_paquetes'.
# El mismo se encarga de mostrar un listado con los depachantes que trabajan en la sucursal seleccionada, junto con los paquetes a entregar.
# Se muestra el numero de envio y direccion del destinatario de cada paquete, al seleccionarlos se crea un listado de paquetes
# los cuales seran asignados al repartidor seleccionado.
@app.route('/asignar_paquetes', methods=['GET', 'POST'])
def asignar_paquetes():
    idsucursal = request.args.get('sucursal_id')
    try:
        if request.method == 'POST':
            repartidores = Repartidor.query.filter(Repartidor.idsucursal == idsucursal).all()
            repartidor_id = request.form['repartidor_id']
            paquetes_ids = request.form.getlist('paquetes_ids')
            
            if not paquetes_ids:
                flash('Por favor, seleccione al menos un paquete para asignar.', 'warning')
                paquetes = Paquete.query.filter_by(entregado=False, idrepartidor=0, idsucursal=idsucursal).all()
                return render_template('asignar_paquetes.html', repartidores=repartidores, paquetes=paquetes, idsucursal=idsucursal)
            
            for paquete_id in paquetes_ids:
                paquete = Paquete.query.get(paquete_id)
                if paquete:
                    paquete.idrepartidor = repartidor_id
            
            db.session.commit()
            flash('Paquetes asignados exitosamente.', 'success')
            return redirect(url_for('asignar_paquetes', sucursal_id=idsucursal))
        
        repartidores = Repartidor.query.filter(Repartidor.idsucursal == idsucursal).all()
        paquetes = Paquete.query.filter_by(entregado=False, idrepartidor=0, idsucursal=idsucursal).all()
        return render_template('asignar_paquetes.html', repartidores=repartidores, paquetes=paquetes, idsucursal=idsucursal)
    
    except Exception as e:
        flash(f'Error al asignar paquetes: {str(e)}', 'error')
        return redirect(url_for('asignar_paquetes', sucursal_id=idsucursal))

# FUNCIONALIDAD 6

# Metodo ingresar_repartidor: Este metodo se activa cuando la ruta es '/repartidor'.
# El mismo obtiene el numero y dni del repartidor desde un formulario, para validar con los datos guardados en la base de datos.
# Si los datos son correctos, muestra las funcionalidades del repartidor.

@app.route('/repartidor', methods=['GET', 'POST'])
def ingresar_repartidor():
    if request.method == 'POST':
        numero_repartidor = request.form.get('NroRepartidor')
        dni = request.form.get('DNI')
        
        if not numero_repartidor or not dni:
            error = "Todos los campos son obligatorios."
            return render_template('repartidor.html', error=error)
        
        repartidor = Repartidor.query.filter_by(numero=numero_repartidor, dni=dni).first()
        
        if repartidor:
            return render_template('acceso_repartidor.html', repartidor=repartidor)
        else:
            error = "Número de repartidor o DNI incorrectos."
            return render_template('repartidor.html', error=error)
    return render_template('repartidor.html')

# FUNCOINALIDAD 7

# Metodo registrar_entrega: este metodo se activa cuando la ruta es 'registrar_entrega'
# En este metodo el repartidor se encarga de seleccionar si un paquete fue entregado o no. 

@app.route('/registrar_entrega', methods=['GET', 'POST'])
def registrar_entrega():
    if request.method == 'POST':
        numero_envio = request.form.get('numero_envio')
        repartidor_id = request.form.get('repartidor_id')
        
        paquete = Paquete.query.filter_by(numeroenvio=numero_envio, idrepartidor=repartidor_id, entregado=False).first()
        
        if not paquete:
            flash('El paquete no está asignado a este repartidor o ya ha sido entregado.', 'error')
            return redirect(url_for('registrar_entrega', repartidor_id=repartidor_id))
        
        entregado = request.form.get('entregado')
        observaciones = request.form.get('observaciones')
        
        if entregado == 'si':
            paquete.entregado = True
            paquete.observaciones = observaciones
        else:
            paquete.observaciones = observaciones
        
        db.session.commit()
        flash('El registro de entrega ha sido actualizado.', 'success')
        return redirect(url_for('registrar_entrega', repartidor_id=repartidor_id))
    
    repartidor_id = request.args.get('repartidor_id')
    return render_template('registrar_entrega.html', repartidor_id=repartidor_id)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
