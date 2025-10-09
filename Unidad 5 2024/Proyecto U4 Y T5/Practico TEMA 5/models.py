from __main__ import app
from flask_sqlalchemy import SQLAlchemy

# Inicializa una instancia de SQLAlchemy con la aplicación Flask
db = SQLAlchemy(app)


class Sucursal(db.Model):
    # Define la tabla Sucursal con sus columnas y relaciones
    __tablename__= 'sucursal'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    numero = db.Column(db.Integer, nullable=False)
    provincia = db.Column(db.String(30), nullable=False)
    localidad = db.Column(db.String(30), nullable=False)
    direccion = db.Column(db.String(60), nullable=False)
    
    # Relación uno a muchos con Paquete: una sucursal puede recibir muchos paquetes
    paquetes = db.relationship('Paquete', backref='sucursal', cascade="all,delete-orphan")
    
    # Relación uno a muchos con Transporte: una sucursal puede ser el destino de muchos transportes
    transportes = db.relationship('Transporte', backref='sucursal', cascade="all,delete-orphan")
    
    # Relación uno a muchos con Repartidor: una sucursal puede tener muchos repartidores
    repartidores = db.relationship('Repartidor', backref='sucursal', cascade="all,delete-orphan")

class Repartidor(db.Model):
    # Define la tabla Repartidor con sus columnas y relaciones
    __tablename__= 'repartidor'
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.Integer, nullable=False)
    nombre = db.Column(db.String(60), nullable=False)
    dni = db.Column(db.String(8), nullable=False)
    
    # Clave foránea para establecer la relación uno a muchos con Sucursal: un repartidor trabaja en una sucursal
    idsucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id'))
    
    # Relación uno a muchos con Paquete: un repartidor puede entregar muchos paquetes
    paquetes = db.relationship('Paquete', backref='repartidor', cascade="all,delete-orphan")

class Paquete(db.Model):
    # Define la tabla Paquete con sus columnas y relaciones
    __tablename__= 'paquete'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    numeroenvio = db.Column(db.Integer, nullable=False)
    peso = db.Column(db.Integer)
    nomdestinatario = db.Column(db.String(60), nullable=False)
    dirdestinatario = db.Column(db.String(100), nullable=False)
    entregado = db.Column(db.Boolean, default=False)
    observaciones = db.Column(db.String(255), default= '')
    
    # Clave foránea para establecer la relación uno a muchos con Sucursal: un paquete es recibido por una sucursal
    idsucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id'))
    
    # Clave foránea para establecer la relación muchos a uno con Transporte: un paquete puede ser transportado por un transporte
    idtransporte = db.Column(db.Integer, db.ForeignKey('transporte.id'))
    idrepartidor= db.Column(db.Integer, db.ForeignKey('repartidor.id'))

class Transporte(db.Model):
    # Define la tabla Transporte con sus columnas y relaciones
    __tablename__= 'transporte'
    id = db.Column(db.Integer, primary_key=True)
    numerotransporte = db.Column(db.Integer(), nullable=False)
    fechahorasalida = db.Column(db.DateTime)
    fechahorallegada = db.Column(db.DateTime)
    
    # Clave foránea para establecer la relación uno a muchos con Sucursal (de llegada): un transporte llega a una sucursal
    idsucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id'))
    
    # Relación uno a muchos con Paquete: un transporte puede transportar muchos paquetes
    paquetes = db.relationship('Paquete', backref='transporte', cascade="all,delete-orphan")



"""
Un repartidor entrega de 1 a muchos paquetes, definido por la relación uno a muchos con Paquete.

De 1 a muchos repartidores trabajan en 1 sucursal, establecido por la relación uno a muchos con Repartidor.

Una sucursal recibe de 1 a muchos paquetes, definido por la relación uno a muchos con Paquete.

De 0 a 1 transporte es responsable de transportar de 1 a muchos paquetes, definido por la relación uno a muchos con Transporte.

De 1 a muchos transportes llegan a 1 sucursal, definido por la clave foránea de Sucursal (llegada) en Transporte.
"""