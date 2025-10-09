from datetime import datetime
from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config.from_pyfile('config.py')
db=SQLAlchemy

from models import *

def mostrar_sucursales():
    """
    Muestra una lista de todas las sucursales con su número, provincia y localidad.
    """
    with app.app_context():
        sucursales = Sucursal.query.order_by(Sucursal.numero).all()
        for sucursal in sucursales:
            print(f"Nro Sucursal: {sucursal.numero}, Provincia: {sucursal.provincia}, Localidad: {sucursal.localidad}")

def seleccionar_sucursal(nro_sucursal):
    """
    Selecciona una sucursal para operar y devuelve el objeto sucursal correspondiente.
    """
    with app.app_context():
        sucursal = Sucursal.query.filter_by(numero=nro_sucursal).first()
        if sucursal:
            print(f"Sucursal seleccionada: {sucursal.numero} - {sucursal.provincia}, {sucursal.localidad}")
            return sucursal
        else:
            print(f"No se encontró la sucursal con el número {nro_sucursal}")
            return None

def registrar_paquete():
    """
    Registra un nuevo paquete en la base de datos.
    """
    peso = float(input("Ingrese el peso del paquete: "))
    nombre_destinatario = input("Ingrese el nombre del destinatario: ")
    direccion_destinatario = input("Ingrese la dirección del destinatario: ")
    numero_sucursal_destino = int(input("Ingrese el número de la sucursal destino: "))
    idrepartidor = 0
    idtransporte = 0

    with app.app_context():
        sucursal_destino = Sucursal.query.filter_by(numero=numero_sucursal_destino).first()
        if not sucursal_destino:
            print(f"No se encontró la sucursal con el número {numero_sucursal_destino}")
            return
        max_valorenvio=db.session.query(db.func.max(Paquete.numeroenvio)).scalar()
        if max_valorenvio is None:
            max_valorenvio=0
        else:
            numero_envio=max_valorenvio + 20

        nuevo_paquete = Paquete(
            numeroenvio=numero_envio,
            peso=peso,
            nomdestinatario=nombre_destinatario,
            dirdestinatario=direccion_destinatario,
            idsucursal=sucursal_destino.id,
            idrepartidor=idrepartidor,
            idtransporte=idtransporte
        )

        try:
            db.session.add(nuevo_paquete)
            db.session.commit()
            print("El paquete ha sido registrado exitosamente.")
        except Exception as e:
            db.session.rollback()
            print(f"Error al registrar el paquete: {str(e)}")

def registrar_salida_transporte():
    """
    Registra la salida de un transporte hacia otra sucursal.
    """
    print("Seleccione la sucursal destino para el transporte:")
    mostrar_sucursales()
    numero_sucursal_destino = int(input("Ingrese el número de la sucursal destino: "))

    with app.app_context():
        sucursal_destino = Sucursal.query.filter_by(numero=numero_sucursal_destino).first()
        
        if not sucursal_destino:
            print(f"No se encontró la sucursal con el número {numero_sucursal_destino}")
            return

        paquetes = Paquete.query.filter_by(entregado=False, idrepartidor=0, idsucursal=sucursal_destino.id, idtransporte=0).all()
        if not paquetes:
            print("No hay paquetes disponibles para el transporte.")
            return

        print("Paquetes disponibles para transporte:")
        for paquete in paquetes:
            print(f"Número de Envío: {paquete.numeroenvio}, Dirección: {paquete.dirdestinatario}")

        paquete_seleccionados = input("Ingrese los números de envío de los paquetes a transportar, separados por comas: ")
        paquete_seleccionados = [int(numero) for numero in paquete_seleccionados.split(',')]
        max_valortransporte=db.session.query(db.func.max(Transporte.numerotransporte)).scalar()
        if max_valortransporte is None:
            max_valortransporte=0
        else:
            max_valortransporte=max_valortransporte + 1
        try:
            # Crear un nuevo transporte
            nuevo_transporte = Transporte(
                numerotransporte=max_valortransporte,
                fechahorasalida=datetime.now(),
                idsucursal=sucursal_destino.id 
            )
            db.session.add(nuevo_transporte)
            db.session.commit()

            # Asignar el ID del nuevo transporte a los paquetes seleccionados
            for numero_envio in paquete_seleccionados:
                paquete = Paquete.query.filter_by(numeroenvio=numero_envio).first()
                if paquete:
                    paquete.idsucursal = sucursal_destino.id
                    paquete.idtransporte = nuevo_transporte.id
            db.session.commit()
            print("El transporte ha sido registrado exitosamente.")
        except Exception as e:
            db.session.rollback()
            print(f"Error al registrar el transporte: {str(e)}")
            
def mostrar_transportes_sinllegar(sucursal_actual):
    """
    Muestra los transportes pendientes de llegada a la sucursal actual.
    """
    with app.app_context():
        transportesinllegar = Transporte.query.filter_by(fechahorallegada=None, idsucursal=sucursal_actual.id).all()
        if not transportesinllegar:
            print("No hay transportes pendientes de llegada a esta sucursal.")
        else:
            print("Transportes pendiente de llegada: ")
            for transporte in transportesinllegar:
                print(f"Nro. Transporte: {transporte.numerotransporte}, Fecha y Hora de Salida: {transporte.fechahorasalida}")

def registrar_llegada_transporte(sucursal_actual):
    """
    Registra la llegada de un transporte seleccionado por el despachante.
    """
    nro_transporte = input("Ingrese el número de transporte que ha llegado: ")

    with app.app_context():
        transporte = Transporte.query.filter_by(numerotransporte=nro_transporte, fechahorallegada=None, idsucursal=sucursal_actual.id).first()
        if not transporte:
            print("No se encontró un transporte pendiente de llegada con ese número.")
            return

        try:
            transporte.fechahorallegada = datetime.now()
            db.session.commit()
            print("La llegada del transporte ha sido registrada exitosamente.")
        except Exception as e:
            db.session.rollback()
            print(f"Error al registrar la llegada del transporte: {str(e)}")

def mostrar_repartidores(sucursal_actual):
    """
    Muestra los repartidores asignados a la sucursal actual.
    """
    with app.app_context():
        repartidores = Repartidor.query.filter_by(idsucursal=sucursal_actual.id).all()
        if not repartidores:
            print("No hay repartidores en la sucursal actual.")
        else:
            print("Repartidores asignados a esta sucursal: ")
            for repartidor in repartidores:
                print(f"Nombre: {repartidor.nombre}, DNI: {repartidor.dni}")

def mostrar_paquetes_sin_asignar(sucursal_actual):
    """
    Muestra los paquetes no entregados y que no tienen repartidor asignado en la sucursal actual.
    """
    with app.app_context():
        paquetes_sin_asignar = Paquete.query.filter_by(entregado=False, idrepartidor=0, idsucursal=sucursal_actual.id).all()
        if not paquetes_sin_asignar:
            print("No hay paquetes disponibles para asignar a un repartidor.")
        else:
            print("Paquetes disponibles para asignar:")
            for paquete in paquetes_sin_asignar:
                print(f"Número de Envío: {paquete.numeroenvio}, Dirección: {paquete.dirdestinatario}")

def asignar_paquetes_a_repartidor(sucursal_actual):
    """
    Asigna paquetes seleccionados a un repartidor seleccionado por el despachante.
    """
    dni_repartidor = input("Ingrese el DNI del repartidor al que desea asignar los paquetes: ")
    numeros_envio_paquetes = input("Ingrese los números de envío de los paquetes a asignar, separados por comas: ")

    with app.app_context():
        repartidor = Repartidor.query.filter_by(dni=dni_repartidor, idsucursal=sucursal_actual.id).first()
        if not repartidor:
            print("No se encontró un repartidor con ese DNI asignado a esta sucursal.")
            return

        numeros_envio_paquetes = [int(numero) for numero in numeros_envio_paquetes.split(',')]
        paquetes_asignados = []

        try:
            for numero_envio in numeros_envio_paquetes:
                paquete = Paquete.query.filter_by(numeroenvio=numero_envio, entregado=False, idrepartidor=0).first()
                if paquete:
                    paquete.idrepartidor = repartidor.id
                    paquetes_asignados.append(paquete)
            db.session.commit()
            print("Los paquetes han sido asignados al repartidor exitosamente.")
        except Exception as e:
            db.session.rollback()
            print(f"Error al asignar los paquetes al repartidor: {str(e)}")

def funcionalidades_despachante(sucursal):
    """
    Da acceso a las funcionalidades correspondientes para un despachante en la sucursal seleccionada.
    """
    print(f"Accediendo a las funcionalidades para el despachante en la sucursal {sucursal.numero} - {sucursal.provincia}, {sucursal.localidad}")
    while True:
        print("\nOpciones del despachante:")
        print("1. Registrar Paquete")
        print("2. Registrar Salida de Transporte")
        print("3. Registrar Llegada de Transporte")
        print("4. Asignar Paquetes a repartidor")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            registrar_paquete()
        elif opcion == '2':
            registrar_salida_transporte()
        elif opcion == '3':
            mostrar_transportes_sinllegar(sucursal)
            registrar_llegada_transporte(sucursal)
        elif opcion == '4':
            mostrar_repartidores(sucursal)
            mostrar_paquetes_sin_asignar(sucursal)
            asignar_paquetes_a_repartidor(sucursal)
        elif opcion == '5':
            break
        else:
            print("Opción no válida, por favor intente de nuevo.")

def acceso_repartidor():
    """
    Permite al repartidor acceder a la aplicación ingresando su número de repartidor y DNI.
    """
    numero_repartidor = input("Ingrese su número de repartidor: ")
    dni = input("Ingrese su DNI: ")

    with app.app_context():
        repartidor = Repartidor.query.filter_by(numero=numero_repartidor, dni=dni).first()
        if repartidor:
            print("Acceso permitido.")
            funcionalidades_repartidor(repartidor)
        else:
            print("Número de repartidor o DNI incorrectos.")

def funcionalidades_repartidor(repartidor):
    """
    Da acceso a las funcionalidades correspondientes para un repartidor.
    """
    print(f"Bienvenido, {repartidor.nombre}. Accediendo a las funcionalidades para repartidores.")
    while True:
        print("\nOpciones para repartidores:")
        print("1. Registrar Entrega de Paquete")
        print("2. Listar Entregas Pendientes")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            registrar_entrega_paquete(repartidor)
        elif opcion == '2':
            listar_entregas_pendientes(repartidor)
        elif opcion == '3':
            break
        else:
            print("Opción no válida, por favor intente de nuevo.")

def registrar_entrega_paquete(repartidor):
    """
    Registra la entrega de un paquete por parte del repartidor.
    """
    numero_envio = input("Ingrese el número de envío del paquete: ")

    with app.app_context():
        paquete = Paquete.query.filter_by(numeroenvio=numero_envio).first()
        if not paquete:
            print("El número de envío no es válido.")
            return

        if paquete.idrepartidor != repartidor.id or paquete.entregado:
            print("El paquete no está asignado a usted o ya ha sido entregado.")
            return

        print("Seleccione una opción:")
        print("1. Entregado")
        print("2. No Entregado")
        opcion = input("Ingrese su opción: ")
        if opcion == '1':
            registrar_entrega_exitosa(paquete)
        elif opcion == '2':
            registrar_no_entrega(paquete)
        else:
            print("Opción no válida.")

def registrar_entrega_exitosa(paquete):
    """
    Registra la entrega exitosa de un paquete.
    """
    nombre_recibidor = input("Ingrese el nombre del recibidor: ")
    dni_recibidor = int(input("Ingrese el DNI del recibidor: "))
    observaciones_adicionales = input("Ingrese observaciones adicionales (opcional): ")
    # Concatenar las observaciones con el nombre y DNI del recibidor
    observaciones = f"Recibido por: {nombre_recibidor}, DNI: {dni_recibidor}. Observaciones: {observaciones_adicionales}"

    try:
        paquete.entregado = True
        paquete.observaciones = observaciones
        db.session.commit()
        print("La entrega ha sido registrada exitosamente.")
        
    except Exception as e:
        db.session.rollback()
        print(f"Error al registrar la entrega del paquete: {str(e)}")

def registrar_no_entrega(paquete):
    """
    Registra que el paquete no pudo ser entregado.
    """
    razon_no_entrega = input("Ingrese la razón por la cual no se pudo entregar el paquete: ")

    try:
        # Actualizar el estado del paquete a "No Entregado"
        paquete.entregado = False
        paquete.observaciones = razon_no_entrega

        # Confirmar los cambios en la base de datos
        db.session.commit()

        print("La no entrega del paquete ha sido registrada exitosamente.")
    except Exception as e:
        # Revertir los cambios en caso de error
        db.session.rollback()
        print(f"Error al registrar la no entrega del paquete: {str(e)}")

def listar_entregas_pendientes(repartidor):
    """
    Lista las entregas pendientes asociadas con el repartidor.
    """
    with app.app_context():
        entregas_pendientes = Paquete.query.filter_by(idrepartidor=repartidor.id, entregado=False).all()
        if entregas_pendientes:
            print("Entregas pendientes:")
            for paquete in entregas_pendientes:
                print(f"Número de Envío: {paquete.numeroenvio}, Dirección: {paquete.dirdestinatario}")
        else:
            print("No tiene entregas pendientes en este momento.")
               
# Función principal para ejecutar las pruebas
if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Crea las tablas en la base de datos

        tipo_usuario = input("Seleccione el tipo de usuario (Despachante / Repartidor): ").lower()
        if tipo_usuario == "despachante":
            print("Listado de sucursales: ")
            mostrar_sucursales()  # Muestra la lista de todas las sucursales
            nro_sucursal = int(input("Seleccione el número de sucursal en la que desea operar: "))
            sucursal = seleccionar_sucursal(nro_sucursal)  # Selecciona la sucursal según el número ingresado
            if sucursal:
                funcionalidades_despachante(sucursal)  # Da acceso a las funcionalidades del despachante en la sucursal seleccionada
        elif tipo_usuario == "repartidor":
            acceso_repartidor()
        else:
            print("Tipo de usuario no válido. Por favor, seleccione 'Despachante' o 'Repartidor'.")

if __name__=='__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)